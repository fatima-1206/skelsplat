"""Pose visualizer shared by Kaggle live demo and local replay. No GPU needed here."""
import io, tarfile, csv, json
from pathlib import Path
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from PIL import Image, ImageDraw

CONDITION_LABELS={'clean':'Normal','view_outlier_80px':'Camera-specific joint outliers (80 px SD)','gaussian_6px':'Gaussian noise (6 px SD)','image_occlusion':'Synthetic image occlusion','image_lowres4x':'4x image downsampling'}
MPI_EDGES=[('pelv','spin'),('spin','neck'),('neck','head'),('head','htop'),('neck','lsho'),('neck','rsho'),('lsho','lelb'),('lelb','lwri'),('lwri','lhan'),('rsho','relb'),('relb','rwri'),('rwri','rhan'),('pelv','lhip'),('lhip','lkne'),('lkne','lank'),('pelv','rhip'),('rhip','rkne'),('rkne','rank')]
COCO_EDGES=[('pelv','neck'),('neck','nose'),('nose','leye'),('nose','reye'),('leye','lear'),('reye','rear'),('neck','lsho'),('neck','rsho'),('lsho','lelb'),('lelb','lwri'),('rsho','relb'),('relb','rwri'),('pelv','lhip'),('lhip','lkne'),('lkne','lank'),('pelv','rhip'),('rhip','rkne'),('rkne','rank')]
COLORS=['#8293a8','#dc725c','#1c9e91']
def mpjpe(p,g):return float(np.linalg.norm(np.asarray(p)-np.asarray(g),axis=-1).mean())
def pose_plot(poses,names,titles):
    names=list(names); poses=[np.asarray(x,dtype=float) for x in poses]
    assert len(poses)==len(titles)==3 and all(x.shape==(19,3) and np.isfinite(x).all() for x in poses)
    edges=MPI_EDGES if 'spin' in names else COCO_EDGES
    edges=[(names.index(a),names.index(b)) for a,b in edges if a in names and b in names]
    xyz=np.concatenate(poses); center=(xyz.min(0)+xyz.max(0))/2; rad=max(float(np.ptp(xyz,axis=0).max())*.55,1.)
    fig=make_subplots(rows=1,cols=3,specs=[[{'type':'scene'}]*3],subplot_titles=titles,horizontal_spacing=.025)
    for i,(pose,color) in enumerate(zip(poses,COLORS),1):
        segments=[[],[],[]]
        for a,b in edges:
            for k in range(3):segments[k].extend([float(pose[a,k]),float(pose[b,k]),None])
        fig.add_trace(go.Scatter3d(x=segments[0],y=segments[1],z=segments[2],mode='lines',line=dict(color=color,width=6),hoverinfo='skip',showlegend=False),row=1,col=i)
        fig.add_trace(go.Scatter3d(x=pose[:,0],y=pose[:,1],z=pose[:,2],mode='markers',marker=dict(size=4,color=color),text=names,hovertemplate='%{text}<br>x=%{x:.1f}<br>y=%{y:.1f}<br>z=%{z:.1f}<extra></extra>',showlegend=False),row=1,col=i)
        scene=dict(aspectmode='cube',camera=dict(eye=dict(x=1.5,y=1.5,z=.8)),xaxis=dict(range=[center[0]-rad,center[0]+rad],title='X (mm)'),yaxis=dict(range=[center[1]-rad,center[1]+rad],title='Y (mm)'),zaxis=dict(range=[center[2]-rad,center[2]+rad],title='Z (mm)'))
        fig.update_layout(**{('scene' if i==1 else f'scene{i}'):scene})
    fig.update_layout(height=510,margin=dict(l=0,r=0,t=65,b=0),template='plotly_white',paper_bgcolor='#ffffff',font=dict(size=12),uirevision=None)
    return fig

def montage(paths,uv=None,labels=('Camera 0','Camera 1','Camera 2','Camera 4')):
    if len(paths)!=4:return None
    tiles=[]
    for i,path in enumerate(paths):
        with Image.open(path) as im:
            im=im.convert('RGB'); w,h=im.size; im.thumbnail((440,440)); x,y=im.size; draw=ImageDraw.Draw(im)
            if uv is not None:
                for a,b in uv[i]:
                    if np.isfinite(a) and np.isfinite(b):
                        a=a*x/w;b=b*y/h;draw.ellipse((a-3,b-3,a+3,b+3),fill='#facc15',outline='#111827')
            tile=Image.new('RGB',(440,470),'#142437');tile.paste(im,((440-x)//2,25));ImageDraw.Draw(tile).text((10,6),labels[i],fill='white');tiles.append(tile)
    canvas=Image.new('RGB',(880,940),'white')
    for i,tile in enumerate(tiles):canvas.paste(tile,((i%2)*440,(i//2)*470))
    return canvas

def load_research_summary(path):
    with open(path,newline='') as f: rows=list(csv.DictReader(f))
    return [[CONDITION_LABELS.get(r['condition'],r['condition']),int(r['completed_pairs']),round(float(r['baseline_final_mean_mm']),3),round(float(r['gated_final_mean_mm']),3),round(float(r['relative_reduction_pct']),2)] for r in rows]

def result_tab(gr,summary):
    gr.Markdown('### Phase 6 research evidence (historical, recovered from rounded notebook logs)\n325 paired results; 78 of 600 prepared clean pairs completed. New demo runs are separate. The strongest mean reduction was **23.41%** for synthetic camera-specific joint outliers; individual cases may worsen.')
    gr.Dataframe(headers=['Condition','Pairs','Baseline MPJPE (mm)','Improved MPJPE (mm)','Reduction (%)'],value=summary,interactive=False)
    gr.Markdown('Panoptic subset: 290/300 valid frames, 17.112 mm final MPJPE (published reference 20.9 mm; different frame selection). Native MPI and Panoptic errors are not a controlled cross-dataset comparison.')

def panoptic_records(archive):
    out={}
    with tarfile.open(archive,'r:*') as t:
        for m in t:
            if m.isfile() and '/predictions/' in m.name and m.name.endswith('.npz'):
                with np.load(io.BytesIO(t.extractfile(m).read()),allow_pickle=False) as z:
                    out[m.name]={k:z[k].copy() for k in ('initial','final','gt','joint_names','source_frame')}
    assert out,'No Panoptic predictions found';return out

def panoptic_view(z):
    b=mpjpe(z['initial'],z['gt']);f=mpjpe(z['final'],z['gt']);names=z['joint_names'].tolist()
    return pose_plot([z['gt'],z['initial'],z['final']],names,['Ground truth',f'DLT initialization | {b:.2f} mm',f'SkelSplat final | {f:.2f} mm']),f'**Saved Panoptic replay, not live inference.** Source frame {int(z["source_frame"])}. DLT {b:.3f} mm → final {f:.3f} mm. This is optimization, not our gated-method comparison.'

def mpi_records(archive):
    # No extraction: only read recorded rows and matching actual coordinates from the tar.
    out={}
    with tarfile.open(archive,'r:*') as t:
        files={m.name:m for m in t.getmembers() if m.isfile()}; index=next((k for k in files if k.endswith('/runs/demo_pairs.json')),None)
        if index is None:return out
        root=index.rsplit('/runs/',1)[0]
        rows=json.load(t.extractfile(files[index]))
        for r in rows:
            pair=[]
            for key in ('baseline','gated'):
                name=root+'/'+r[key]['prediction']
                with np.load(io.BytesIO(t.extractfile(files[name]).read()),allow_pickle=False) as z:pair.append({k:z[k].copy() for k in ('initial','final','gt','joint_names','source_frame')})
            assert int(pair[0]['source_frame'])==int(pair[1]['source_frame']) and np.allclose(pair[0]['gt'],pair[1]['gt'])
            out[r['id']]=(r,pair)
    return out

def mpi_view(record):
    r,(b,g)=record; bm=mpjpe(b['final'],b['gt']);gm=mpjpe(g['final'],g['gt']);delta=bm-gm
    return pose_plot([b['gt'],b['final'],g['final']],b['joint_names'].tolist(),['Ground truth',f'Baseline | {bm:.2f} mm',f'Gated | {gm:.2f} mm']),f'**Saved Phase 7 example (not Phase 6).** {r["condition"]}, frame {int(b["source_frame"])}. Baseline {bm:.3f} mm, gated {gm:.3f} mm; reduction {delta:.3f} mm ({100*delta/bm:.2f}% if baseline > 0).' if bm>0 else 'Saved Phase 7 example; baseline MPJPE is zero.'
