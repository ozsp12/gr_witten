#!/usr/bin/env python3
"""Reproduce the computational supplement to Lecture 01.

Numerical checks are finite examples, not proofs of global theorems.
Run: python verify.py [--lean]
"""
from pathlib import Path
import argparse
import csv
import math
import platform
import shutil
import subprocess

import numpy as np
import scipy
from scipy.integrate import quad, solve_ivp
import sympy as sp
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator

ROOT = Path(__file__).resolve().parent
TABLES = ROOT / 'tables'
FIGURES = ROOT / 'figures'
TABLES.mkdir(exist_ok=True)
FIGURES.mkdir(exist_ok=True)
RNG = np.random.default_rng(539)
TOL = 1e-10
SUMMARY = []
plt.rcParams.update({'font.family':'serif','font.size':10,'axes.labelsize':11,
                     'legend.fontsize':8,'axes.spines.top':False,
                     'axes.spines.right':False,'mathtext.fontset':'stix',
                     'figure.dpi':120,'savefig.dpi':220})


def csv_write(name, rows):
    if not rows:
        raise ValueError(f'No data for {name}')
    with (TABLES / (name + '.csv')).open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def record(test_id, section, equation, description, method, framework,
           expected, computed, error='', tolerance='', passed=None, detail=''):
    version = {'SymPy':sp.__version__, 'NumPy':np.__version__,
               'SciPy':scipy.__version__, 'Lean 4':'v4.19.0 (target)'}.get(framework,'')
    SUMMARY.append(dict(test_id=test_id,section=section,equation=equation,
        description=description,method=method,framework=framework,framework_version=version,
        expected_result=expected,computed_result=computed,absolute_error=error,
        tolerance=tolerance,status='SKIPPED' if passed is None else ('PASS' if passed else 'FAIL'),detail=detail))


def symbolic(test_id, section, equation, description, residual):
    residual = sp.simplify(residual)
    record(test_id,section,equation,description,'Symbolic','SymPy','0',str(residual),
           0 if residual==0 else '',0,residual==0)


def numeric(test_id, section, equation, description, error, tolerance=TOL,
            framework='NumPy', expected='residual <= tolerance', detail=''):
    error = float(error)
    record(test_id,section,equation,description,'Numerical',framework,expected,
           f'{error:.16g}',error,tolerance,np.isfinite(error) and error<=tolerance,detail)


def save(fig, name):
    fig.tight_layout(pad=1.0)
    fig.savefig(FIGURES/(name+'.png'), bbox_inches='tight', facecolor='white')
    plt.close(fig)


def flat_lengths(points):
    """Exact lengths of polygonal causal segments; reject spacelike inputs."""
    d = np.diff(np.asarray(points,dtype=float),axis=0)
    dt = d[:,0]
    dx2 = np.sum(d[:,1:]**2,axis=1)
    interval = dt**2-dx2
    if np.any(dt<=0) or np.min(interval)<-1e-12:
        raise ValueError('Noncausal polygon')
    return np.sqrt(dt**2+dx2).sum(), np.sqrt(np.maximum(interval,0)).sum()


def diamond(ax, T=1):
    ax.plot([0,T/2,0,-T/2,0],[0,T/2,T,T/2,0], 'k--',lw=.9)
    ax.set(xlabel='$x$',ylabel='$t$',aspect='equal',xlim=(-.57*T,.57*T),ylim=(-.05*T,1.05*T))
    ax.annotate('$p$',(0,0),xytext=(5,3),textcoords='offset points')
    ax.annotate('$q$',(0,T),xytext=(5,-11),textcoords='offset points')


def minkowski():
    v=sp.symbols('v', real=True)
    T=sp.symbols('T',positive=True)
    symbolic('S01',2,'(2.7)-(2.8)','Causal tangent norm in time parametrization',
             (sp.Matrix([1,v]).T*sp.diag(-1,1)*sp.Matrix([1,v]))[0]-(v*v-1))
    tangent=sp.Matrix([1,v])
    r_h=sp.simplify((tangent.T*sp.eye(2)*tangent)[0]-(1+v*v))
    r_g=sp.simplify(-(tangent.T*sp.diag(-1,1)*tangent)[0]-(1-v*v))
    record('S02',3,'(3.5),(3.10)','Squared auxiliary and Lorentzian integrands from metric contractions',
           'Symbolic','SymPy','both zero',str([r_h,r_g]),0,0,r_h==0 and r_g==0)
    n=sp.symbols('n',positive=True,integer=True)
    symbolic('S03',3,'(3.3)','Oscillatory family: displacement at 1/(2n)',sp.sin(sp.pi*n/(2*n))-1)
    symbolic('S04',3,'(3.3)','Oscillatory family: parameter interval tends to zero',sp.limit(1/(2*n),n,sp.oo))
    # Algebraic identity underlying the reverse triangle inequality in 1+1.
    a,b,c,d=sp.symbols('a b c d',real=True)
    symbolic('S05',3,'(3.12)-(3.14)','Lorentzian reverse Cauchy-Schwarz identity in 1+1',
             (a*c-b*d)**2-(a*a-b*b)*(c*c-d*d)-(a*d-b*c)**2)
    rows=[]
    bound_errors=[]; proper_errors=[]; increment_errors=[]; reverse_errors=[]
    for dim in [1,2,3]:
        for trial in range(100):
            # Opposite velocities with equal-duration segments force fixed endpoints.
            velocities=RNG.normal(size=(12,dim))
            velocities *= (RNG.uniform(0,.999,size=(12,1))/np.linalg.norm(velocities,axis=1)[:,None])
            velocities=np.concatenate([velocities,-velocities]); RNG.shuffle(velocities)
            dt=1/len(velocities)
            increments=np.column_stack([np.full(len(velocities),dt),velocities*dt])
            points=np.vstack([np.zeros(dim+1),np.cumsum(increments,axis=0)])
            lh,lg=flat_lengths(points)
            norm=np.linalg.norm(increments,axis=1)
            ds=norm/lh
            bh=max(0,1-lh,lh-math.sqrt(2)); bg=max(0,lg-1)
            be=max(0,float(np.max(ds/math.sqrt(2)-dt)))
            bound_errors.append(bh); proper_errors.append(bg);increment_errors.append(be)
            # Check reverse triangle inequality for independent causal pairs in dimension d+1.
            u,w=increments[:2]
            def tau(z): return math.sqrt(max(0,z[0]**2-np.dot(z[1:],z[1:])))
            reverse_errors.append(max(0,tau(u)+tau(w)-tau(u+w)))
            rows.append(dict(spatial_dimension=dim,trial=trial,segments=len(velocities),
                             L_h=lh,L_g=lg,auxiliary_lower=1,auxiliary_upper=math.sqrt(2),
                             proper_upper=1,arclength_bound_violation=be,
                             endpoint_error=np.linalg.norm(points[-1]-np.r_[1,np.zeros(dim)])))
    csv_write('minkowski_length_bounds',rows)
    numeric('N01',3,'(3.6)','Auxiliary-length bound on 300 causal polygons',max(bound_errors))
    numeric('N02',3,'(3.11)','Proper-time upper bound on the same polygons',max(proper_errors))
    numeric('N03',3,'(3.8)','Normalized h-arclength lower time-increment bound',max(increment_errors))
    numeric('N04',3,'(3.12)-(3.14)','Reverse triangle inequality on 300 causal increment pairs',max(reverse_errors))
    numeric('N05',3,'(3.1)','Endpoint construction error',max(r['endpoint_error'] for r in rows))
    fig,ax=plt.subplots(figsize=(3.4,3.5)); diamond(ax)
    t=np.linspace(0,1,301)
    ax.plot(np.zeros_like(t),t,'k-',lw=1.6,label='Inertial')
    ax.plot(.22*np.sin(np.pi*t),t,'k-.',lw=1.2,label='Timelike')
    ax.plot([0,-.5,0],[0,.5,1],color='.45',lw=1.6,label='Piecewise null')
    ax.legend(loc='upper left',bbox_to_anchor=(1.0,1),frameon=False)
    save(fig,'minkowski_causal_curves')
    # Sharpness, null endpoints, and strict upper semicontinuity.
    rows=[]
    for n0 in [1,2,4,8,16,32,64,128]:
        t=np.linspace(0,1,2*n0+1); x=(np.arange(2*n0+1)%2)/(2*n0)
        lh,lg=flat_lengths(np.c_[t,x]); error=np.max(x)
        rows.append(dict(n=n0,segments=2*n0,uniform_distance=error,L_h=lh,L_g=lg,limit_L_g=1))
    csv_write('zigzag_convergence',rows)
    numeric('N06',3,'(3.6),(3.16)','Zigzags saturate upper auxiliary bound and have zero proper time',
            max(max(abs(r['L_h']-math.sqrt(2)),abs(r['L_g'])) for r in rows))
    numeric('N07',3,'(3.7),(3.13)','Straight null segment and inertial segment length checks',
            max(abs(flat_lengths([[0,0],[1,1]])[1]),abs(flat_lengths([[0,0],[1,0]])[0]-1),abs(flat_lengths([[0,0],[1,0]])[1]-1)))
    symbolic('S06',3,'(3.16)','Zigzag uniform error tends to zero',sp.limit(1/(2*n),n,sp.oo))
    fig,axs=plt.subplots(1,2,figsize=(6.1,3.1))
    for n0,ls in [(1,':'),(4,'--'),(16,'-')]:
        t=np.linspace(0,1,2*n0+1);x=(np.arange(2*n0+1)%2)/(2*n0)
        axs[0].plot(x,t,ls,color='k',lw=1,label=f'$n={n0}$')
    axs[0].plot([0,0],[0,1],color='.5',lw=1.5,label='Limit')
    axs[0].set(xlabel='$x$',ylabel='$t$');axs[0].legend(frameon=False)
    axs[1].loglog([r['n'] for r in rows],[r['uniform_distance'] for r in rows],'ko-',ms=3)
    axs[1].set(xlabel='$n$',ylabel=r'$\|\gamma_n-\gamma\|_\infty$')
    save(fig,'upper_semicontinuity')
    # Partition sums versus independently integrated smooth proper time.
    rows=[]; exact=quad(lambda t: math.sqrt(1-(.25*math.pi*math.cos(math.pi*t))**2),0,1,epsabs=1e-13,epsrel=1e-13)[0]
    for n0 in [1,2,4,8,16,32,64,128,256,512,1024,2048]:
        t=np.linspace(0,1,n0+1);x=.25*np.sin(np.pi*t)
        _,psum=flat_lengths(np.c_[t,x]); rows.append(dict(partitions=n0,partition_sum=psum,integral=exact,absolute_error=abs(psum-exact)))
    csv_write('partition_convergence',rows)
    sums=np.array([r['partition_sum'] for r in rows]);
    numeric('N08',3,'(3.13)-(3.15)','Dyadic partition upper bounds and monotone refinement',max(0,np.max(np.diff(sums)),exact-sums.min()))
    numeric('N09',3,'(3.14)','Finest polygonal approximation vs independent quadrature',rows[-1]['absolute_error'],1e-6,'SciPy')
    # Punctured spacetime: analytic triangular detours and polygonal calculation.
    eps=sp.symbols('epsilon',positive=True)
    symbolic('S07',4,'(4.2)','Detour proper-time limit',sp.limit(sp.sqrt(T*T-4*eps*eps),eps,0,dir='+')-T)
    rows=[]
    for e in [.4,.2,.1,.05,.01,.005,.001,.0001]:
        lh,lg=flat_lengths([[0,0],[.5,e],[1,0]])
        ref=math.sqrt(1-4*e*e)
        rows.append(dict(epsilon=e,L_h=lh,L_g=lg,analytic_tau=ref,supremum=1,deficit=1-lg,uniform_distance=e))
    csv_write('punctured_minkowski',rows)
    numeric('N10',4,'(4.2)','Triangular detour proper-time formula',max(abs(r['L_g']-r['analytic_tau']) for r in rows))
    numeric('N11',4,'(4.2)','Detours remain below supremum and approach it monotonically',max(0,max(r['L_g']-1 for r in rows),-min(np.diff([r['L_g'] for r in rows]))))
    fig,axs=plt.subplots(1,2,figsize=(6.2,3.3));diamond(axs[0]);
    for e,ls in [(.4,':'),(.2,'--'),(.05,'-')]:axs[0].plot([0,e,0],[0,.5,1],'k',ls=ls,lw=1,label=f'$\\epsilon={e}$')
    axs[0].plot(0,.5,'o',mfc='white',mec='k',ms=7,zorder=5);axs[0].legend(loc='lower left',frameon=False)
    axs[1].loglog([r['epsilon'] for r in rows],[r['deficit'] for r in rows],'ko-',ms=3,label=r'$1-\tau_\epsilon$')
    ee=np.array([r['epsilon'] for r in rows]);axs[1].loglog(ee,2*ee**2,'k--',label=r'$2\epsilon^2$')
    axs[1].set(xlabel=r'$\epsilon$',ylabel='Proper-time deficit');axs[1].legend(frameon=False)
    save(fig,'punctured_minkowski')


def ads():
    s,L=sp.symbols('sigma L',positive=True); t=sp.symbols('t',real=True)
    g=sp.diag(-1,1)*L**2/sp.sin(s)**2; coords=[t,s];inv=g.inv();
    Gamma=[[[sp.simplify(sum(inv[i,k]*(sp.diff(g[k,j],coords[l])+sp.diff(g[k,l],coords[j])-sp.diff(g[j,l],coords[k]))/2 for k in range(2))) for l in range(2)] for j in range(2)] for i in range(2)]
    expected=[[[0,-sp.cot(s)],[-sp.cot(s),0]],[[-sp.cot(s),0],[0,-sp.cot(s)]]]
    residuals=[sp.simplify(Gamma[i][j][k]-expected[i][j][k]) for i in range(2) for j in range(2) for k in range(2)]
    record('S08',4,'(4.4)','All eight Christoffel components from metric differentiation','Symbolic','SymPy','all zero',str(residuals),0,0,all(r==0 for r in residuals))
    symbolic('S09',4,'(4.3)-(4.5)','Conformal null tangent (+ spatial direction)',(sp.Matrix([1,1]).T*g*sp.Matrix([1,1]))[0])
    symbolic('S10',4,'(4.3)-(4.5)','Conformal null tangent (- spatial direction)',(sp.Matrix([1,-1]).T*g*sp.Matrix([1,-1]))[0])
    e,A=sp.symbols('epsilon A',positive=True)
    symbolic('S11',4,'(4.8)','Scaled dwell proper-time asymptote',sp.limit(e*(A+2*e)/sp.sin(e),e,0,dir='+')-A)
    symbolic('S12',4,'(4.8)','Dwell contribution exactly at left threshold has finite limit',sp.limit(2*e/sp.sin(e),e,0,dir='+')-2)
    symbolic('S13',4,'(4.4)','Spatial distance primitive: log tan(sigma/2)',sp.diff(sp.log(sp.tan(s/2)),s)-1/sp.sin(s))
    # Exact rational fractions of pi avoid misclassifying equality.
    from fractions import Fraction as F
    rows=[]; matches=[]
    for s0 in [F(1,5),F(1,2),F(4,5)]:
        for s1 in [F(1,4),F(1,2),F(3,4)]:
            th=min(s0+s1,2-s0-s1); low=abs(s1-s0)
            for dt in sorted(set([low, (low+th)/2, th,th+F(1,10)])):
                # In the ambient flat diamond the extreme sigma coordinates follow
                # from intersecting the two lines of the appropriate null slopes.
                smin=(s0+s1-dt)/2;smax=(s0+s1+dt)/2
                intersects=smin<=0 or smax>=1
                predicted=dt>=th;matches.append(intersects==predicted)
                rows.append(dict(sigma0_over_pi=str(s0),sigma1_over_pi=str(s1),delta_t_over_pi=str(dt),
                      threshold_over_pi=str(th),ambient_sigma_min_over_pi=str(smin),ambient_sigma_max_over_pi=str(smax),
                      predicted_noncompact=predicted,closure_touches_boundary=intersects))
    csv_write('ads_diamond_thresholds',rows)
    record('E01',4,'(4.6)','Exact rational boundary-contact classification','Exact','Python fractions','all cases agree',f'{sum(matches)}/{len(matches)}',sum(not x for x in matches),0,all(matches),'Includes null-related and threshold-equality cases.')
    fig,axs=plt.subplots(1,3,figsize=(7.2,3.0),sharey=True)
    for ax,Tt,title in zip(axs,[2,math.pi,4.1],['Below threshold','At threshold','Above threshold']):
        sigma0=math.pi/2; xx=np.linspace(0,math.pi,500); lo=abs(xx-sigma0);hi=Tt-abs(xx-sigma0)
        ax.fill_between(xx,lo,hi,where=hi>=lo,color='.83');ax.plot(xx,np.where(hi>=lo,lo,np.nan),'k-',lw=.9);ax.plot(xx,np.where(hi>=lo,hi,np.nan),'k-',lw=.9)
        ax.axvline(0,color='k',ls='--',lw=.8);ax.axvline(math.pi,color='k',ls='--',lw=.8);ax.scatter([sigma0,sigma0],[0,Tt],c='k',s=10,zorder=5)
        ax.set(xlim=(-.08,math.pi+.08),ylim=(-.12,4.35),xlabel=r'$\sigma$',title=title,xticks=[0,math.pi/2,math.pi],xticklabels=['0',r'$\pi/2$',r'$\pi$'])
    axs[0].set_ylabel('$t$');save(fig,'ads_causal_diamonds')
    rows=[];s0=1.1;s1=1.3;Tt=3.4;A0=Tt-s0-s1;LL=1.
    for eps in np.geomspace(.2,1e-5,21):
        dwell=Tt-(s0-eps)-(s1-eps)
        tau=LL*dwell/math.sin(eps);ref=LL*A0/eps
        rows.append(dict(epsilon=eps,sigma0=s0,sigma1=s1,delta_t=Tt,L=LL,dwell_time=dwell,proper_time=tau,asymptotic=ref,relative_error=abs(tau/ref-1),scaled_proper_time=eps*tau,threshold_dwell=2*LL*eps/math.sin(eps)))
    csv_write('ads_proper_time',rows)
    numeric('N12',4,'(4.8)','Scaled AdS dwell time approaches positive asymptotic coefficient',abs(rows[-1]['scaled_proper_time']-LL*A0),3e-5)
    numeric('N13',4,'(4.8)','Threshold-equality dwell contribution approaches 2L',abs(rows[-1]['threshold_dwell']-2*LL),1e-9)
    fig,ax=plt.subplots(figsize=(4.8,3.2));ax.loglog([r['epsilon'] for r in rows],[r['proper_time'] for r in rows],'ko-',ms=3,label='Exact dwell contribution');ax.loglog([r['epsilon'] for r in rows],[r['asymptotic'] for r in rows],'k--',label=r'$L(\Delta t-\sigma_0-\sigma_1)/\epsilon$');ax.set(xlabel=r'$\epsilon$',ylabel=r'$\Delta\tau_\epsilon$');ax.legend(frameon=False);save(fig,'ads_proper_time_divergence')
    # Null escape times and domain of dependence in the conformal strip.
    rows=[];checks=[]
    for f in [F(1,10),F(1,4),F(1,2),F(3,4),F(9,10)]:
        b=min(f,1-f)
        for t0 in [-b-F(1,20),-b,-b/2,F(0),b/2,b,b+F(1,20)]:
            inside=abs(t0)<b
            # Explicit causal escape exists if at least one boundary is reachable
            # before, or at, the time of S. Equality is excluded (boundary absent).
            escape=(abs(t0)>=f or abs(t0)>=1-f)
            checks.append(inside== (not escape))
            rows.append(dict(sigma_over_pi=str(f),t_over_pi=str(t0),left_escape_time_over_pi=str(f),right_escape_time_over_pi=str(1-f),in_domain=inside,null_escape_avoids_S=escape))
    csv_write('ads_cauchy_horizons',rows)
    record('E02',5,'(5.8)','Exact null-escape classification including horizons','Exact','Python fractions','all cases agree',f'{sum(checks)}/{len(checks)}',sum(not x for x in checks),0,all(checks),'Finite explicit endpoint cases; not a global theorem proof.')
    fig,ax=plt.subplots(figsize=(4.1,3.6));xx=np.linspace(0,math.pi,501);b=np.minimum(xx,math.pi-xx);ax.fill_between(xx,-b,b,color='.85');ax.plot(xx,b,'k--',lw=1);ax.plot(xx,-b,'k--',lw=1);ax.plot([0,math.pi],[0,0],'k-',lw=1.3);ax.axvline(0,ls=':',color='k');ax.axvline(math.pi,ls=':',color='k');ax.text(math.pi/2,.5,r'$D^+(S)$',ha='center');ax.text(math.pi/2,-.65,r'$D^-(S)$',ha='center');ax.text(math.pi-.15,.08,'$S$',ha='right');ax.set(xlabel=r'$\sigma$',ylabel='$t$',xlim=(-.12,math.pi+.12),ylim=(-1.85,1.85),xticks=[0,math.pi/2,math.pi],xticklabels=['0',r'$\pi/2$',r'$\pi$']);save(fig,'ads_cauchy_horizons')
    # Integrate independently from metric-derived Christoffel components.
    gfun=sp.lambdify((s,L),g,'numpy'); gf=sp.lambdify((s,L),Gamma,'numpy')
    def ode(tau,y):
        vel=y[2:];gam=np.asarray(gf(y[1],1.),float);return np.r_[vel,-np.einsum('ijk,j,k->i',gam,vel,vel)]
    rows=[];endpoint_errors=[];norm_errors=[];energy_errors=[];max_residual=[]
    fig,ax=plt.subplots(figsize=(4.6,4.1));sigma0=1.1
    for idx,rap in enumerate([-1.2,-.8,-.4,0,.4,.8,1.2]):
        y0=[0,sigma0,math.sin(sigma0)*math.cosh(rap),math.sin(sigma0)*math.sinh(rap)]
        ts=np.linspace(0,math.pi,401)
        sol=solve_ivp(ode,(0,math.pi),y0,t_eval=ts,dense_output=True,rtol=2e-11,atol=2e-12,method='DOP853',max_step=.035)
        if not sol.success: raise RuntimeError(sol.message)
        err=np.linalg.norm(sol.y[:2,-1]-[math.pi,math.pi-sigma0]);endpoint_errors.append(err)
        energy0=y0[2]/math.sin(sigma0)**2
        for j,(tau,y) in enumerate(zip(ts,sol.y.T)):
            norm=float(y[2:]@gfun(y[1],1.)@y[2:]);energy=y[2]/math.sin(y[1])**2
            ne=abs(norm+1);en=abs(energy-energy0);norm_errors.append(ne);energy_errors.append(en)
            # Dense-output centered derivative at interior nodes, independent of RHS.
            resid=''
            if 0<j<len(ts)-1:
                h=1e-5; deriv=(sol.sol(tau+h)-sol.sol(tau-h))/(2*h)
                resid=float(np.max(np.abs(deriv-ode(tau,y))));max_residual.append(resid)
            rows.append(dict(rapidity=rap,proper_time=tau,t=y[0],sigma=y[1],t_dot=y[2],sigma_dot=y[3],norm=norm,energy=energy,norm_error=ne,energy_error=en,ode_fd_residual=resid,final_endpoint_error=err if j==len(ts)-1 else ''))
        ax.plot(sol.y[1],sol.y[0],['-',':','--','-.'][idx%4],color=str(.1+.09*idx),lw=1.15)
    csv_write('ads_geodesics',rows)
    numeric('N14',4,'Sec. 4','Antipodal refocusing for seven initial rapidities',max(endpoint_errors),1e-8,'SciPy')
    numeric('N15',4,'(4.4)','Timelike normalization along all integrated geodesics',max(norm_errors),1e-8,'SciPy')
    numeric('N16',4,'(4.4)','Conserved energy along all integrated geodesics',max(energy_errors),1e-8,'SciPy')
    numeric('N17',4,'(4.4)','Dense-output finite-difference geodesic residual',max(max_residual),1e-6,'SciPy',detail='Centered difference step 1e-5; residual is not a global error bound.')
    ax.axvline(0,color='k',ls=':',lw=.8);ax.axvline(math.pi,color='k',ls=':',lw=.8);ax.scatter([sigma0,math.pi-sigma0],[0,math.pi],c='k',s=18,zorder=6);ax.set(xlabel=r'$\sigma$',ylabel='$t$',xlim=(-.05,math.pi+.05),ylim=(-.08,math.pi+.08),xticks=[0,math.pi/2,math.pi],xticklabels=['0',r'$\pi/2$',r'$\pi$']);save(fig,'ads_geodesic_refocusing')
    # A concrete local bound (4.10)-(4.11), (6.2) on a compact strip.
    # h=dt²+dsigma². For |d sigma/dt|<=1, kappa=1/sqrt(2).
    # For sigma in [pi/4,3pi/4], A_K=sqrt(2)*L.
    r=RNG.uniform(-1,1,1000);sigma=RNG.uniform(math.pi/4,3*math.pi/4,1000)
    hn=np.sqrt(1+r*r);gn=np.sqrt(1-r*r)/np.sin(sigma)
    numeric('N18',4,'(4.10)-(4.11)','Local coordinate cone bound for AdS with Euclidean h',max(0,np.max(hn/math.sqrt(2)-1)))
    numeric('N19',6,'(6.2)','Metric norm comparison on compact AdS substrip',max(0,np.max(gn-math.sqrt(2)*hn)))
    # Hyperboloid and uniformly accelerated worldline in Sec. 5.
    x=sp.symbols('x',real=True);u=sp.symbols('u',real=True)
    symbolic('S14',5,'(5.2)','Induced metric on spacelike hyperbola',1-sp.diff(sp.sqrt(1+x*x),x)**2-1/(1+x*x))
    symbolic('S15',5,'(5.2)','Rindler worldline timelike normalization',-sp.cosh(u)**2+sp.sinh(u)**2+1)
    symbolic('S16',5,'(5.2)','Rindler worldline invariant excludes future hyperbola',sp.cosh(u)**2-sp.sinh(u)**2-1)


def formal(run_lean):
    if not run_lean or not shutil.which('lake'):
        reason='Lean/Lake not available' if not shutil.which('lake') else 'Run python verify.py --lean to enable formal checks'
        for test,eq,desc in [('F01','(2.7),(3.7)','Convexity of the closed 1+1 causal cone'),('F02','(3.6),(3.11)','Squared flat length integrand bounds'),('F03','(3.12)-(3.14)','Reverse Cauchy-Schwarz identity and inequality'),('F04','(4.3)','Positive conformal factor preserves causal sign')]:
            record(test,3 if test!='F04' else 4,eq,desc,'Formal','Lean 4','kernel acceptance','not executed',passed=None,detail=reason)
        return
    proc=subprocess.run(['lake','env','lean','Verification.lean'],cwd=ROOT,capture_output=True,text=True)
    for test,eq,desc in [('F01','(2.7),(3.7)','Convexity of the closed 1+1 causal cone'),('F02','(3.6),(3.11)','Squared flat length integrand bounds'),('F03','(3.12)-(3.14)','Reverse Cauchy-Schwarz identity and inequality'),('F04','(4.3)','Positive conformal factor preserves causal sign')]:
        record(test,3 if test!='F04' else 4,eq,desc,'Formal','Lean 4','kernel acceptance',f'Lean exit code {proc.returncode}',passed=proc.returncode==0,detail=(proc.stdout+proc.stderr).strip()[-1000:] if proc.returncode else 'Complete candidate file accepted')


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--lean',action='store_true',help='Check Lean file using an already prepared Lake/Mathlib environment');args=parser.parse_args()
    minkowski();ads();formal(args.lean)
    csv_write('verification_summary',SUMMARY)
    csv_write('environment',[dict(component=k,version=v) for k,v in [('Python',platform.python_version()),('NumPy',np.__version__),('SciPy',scipy.__version__),('SymPy',sp.__version__),('Matplotlib',matplotlib.__version__),('RNG seed','539')]])
    counts={s:sum(r['status']==s for r in SUMMARY) for s in ['PASS','FAIL','SKIPPED']}
    for r in SUMMARY: print(f"{r['status']:7s} {r['test_id']} {r['description']}")
    print(counts)
    if counts['FAIL']:raise SystemExit(1)

if __name__=='__main__': main()
