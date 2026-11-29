"""Offline CPU replay only. Full live inference is in Notebook 07 on Kaggle."""
import argparse
from pathlib import Path
import gradio as gr
from demo_ui import panoptic_records,panoptic_view,mpi_records,mpi_view,result_tab,load_research_summary

def build_app(root,mpi_archive=None):
    pan=panoptic_records(root.parent/'local_only/recovery/phase_01/Panoptic_Reproduction_Recovery.tar.gz')
    mpi=mpi_records(mpi_archive) if mpi_archive else {}
    summary=load_research_summary(root/'phase6_recovered_summary.csv')
    pkeys=list(pan); mkeys=list(mpi)
    with gr.Blocks(title='SkelSplat | Research replay') as app:
        gr.Markdown('# SkelSplat | Research replay\n**CPU / offline saved-result viewer. No live detection or Gaussian optimization occurs here.** For genuine live inference, use Notebook 07 on Kaggle GPU.')
        with gr.Tab('Panoptic reproduction'):
            frame=gr.Dropdown(pkeys,value=pkeys[0],label='Verified saved pose')
            plot=gr.Plot(); details=gr.Markdown(); button=gr.Button('View saved pose',variant='primary')
            def show(k):return panoptic_view(pan[k])
            button.click(show,frame,[plot,details]);app.load(show,frame,[plot,details])
        with gr.Tab('MPI comparison'):
            if mkeys:
                frame2=gr.Dropdown(mkeys,value=mkeys[0],label='Fresh Phase 7 saved comparison');plot2=gr.Plot();detail2=gr.Markdown();btn2=gr.Button('View comparison');btn2.click(lambda k:mpi_view(mpi[k]),frame2,[plot2,detail2]);app.load(lambda k:mpi_view(mpi[k]),frame2,[plot2,detail2])
            else:gr.Markdown('No Phase 7 pose archive supplied. Run the Kaggle notebook and download `MPI_Phase7_Demo_Recovery.tar.gz`, then launch with `--mpi-archive path/to/archive`. Phase 6 coordinates are unavailable and cannot be reconstructed from MPJPE logs.')
        with gr.Tab('Research results'):result_tab(gr,summary)
    return app
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--mpi-archive',type=Path);p.add_argument('--port',type=int,default=7860);args=p.parse_args()
    build_app(Path(__file__).resolve().parent,args.mpi_archive).launch(server_name='127.0.0.1',server_port=args.port,share=False)
