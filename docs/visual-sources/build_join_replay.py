"""Build a three-step visual from the tracked pandas join practice."""
from contextlib import redirect_stdout
from io import StringIO
import runpy
from pathlib import Path
from PIL import Image
from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.figure import Figure
from matplotlib.patches import FancyBboxPatch

root=Path(__file__).resolve().parents[2]
with redirect_stdout(StringIO()):
    source=runpy.run_path(str(root/"week01-pandas/d4_joins.py"))
orders,users=source["orders"],source["users"]
keys=sorted(set(orders["user_id"])|set(users["user_id"]))
specs=[("inner","Both sides"),("left","Keep every order"),("outer","Keep keys from both sides")]
bg,ink,muted,teal="#f5f7ef","#183f3c","#476a62","#0a654e"
frames=[]
for i,(how,short) in enumerate(specs,1):
    result=orders.merge(users,on="user_id",how=how)
    included=set(result["user_id"])
    fig=Figure(figsize=(7.2,3.75),dpi=100,facecolor=bg)
    canvas=FigureCanvasAgg(fig)
    ax=fig.add_axes([0,0,1,1]);ax.set_axis_off()
    ax.text(.06,.91,"DATA ANALYSIS WORKBOOK  /  JOIN",fontsize=11,color=teal,weight="bold",va="center")
    ax.text(.06,.79,how.upper(),fontsize=24,color=ink,weight="bold",va="center")
    ax.text(.06,.65,short,fontsize=13,color=muted,va="center")
    ax.text(.93,.79,f"{len(result)} rows",fontsize=20,color=teal,weight="bold",va="center",ha="right")
    ax.text(.93,.65,f"STEP {i} / 3",fontsize=11,color=muted,va="center",ha="right")
    for j,key in enumerate(keys):
        x=.06+j*.225;yes=key in included
        face="#d8efe1" if yes else "#e7e9e2"
        ax.add_patch(FancyBboxPatch((x,.21),.195,.31,boxstyle="round,pad=.008,rounding_size=.025",linewidth=1,edgecolor="#74a58c" if yes else "#c1c7bc",facecolor=face))
        ax.text(x+.098,.42,str(key),fontsize=21,weight="bold",ha="center",va="center",color=ink if yes else muted)
        ax.text(x+.098,.30,"Kept" if yes else "Not kept",fontsize=11,ha="center",va="center",color=teal if yes else muted)
    ax.text(.06,.085,"Real output from the bundled pandas exercise  /  user_id",fontsize=10,color=muted)
    canvas.draw()
    frames.append(Image.frombytes("RGBA",canvas.get_width_height(),bytes(canvas.buffer_rgba())).convert("RGB"))
out=root/"docs/media/join-comparison.gif"
frames[0].save(out,save_all=True,append_images=frames[1:],duration=[1500,1500,2200],optimize=True)
print(f"{out.name}: {len(frames)} frames, {out.stat().st_size} bytes")
