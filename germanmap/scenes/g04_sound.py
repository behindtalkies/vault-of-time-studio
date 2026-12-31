import subprocess,sys,os
K=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
subprocess.run([sys.executable,'-W','ignore',K+'/engine/autosound.py',K+'/scenes/g04.py',K+'/voice/t4.wav',sys.argv[1]],check=True)
