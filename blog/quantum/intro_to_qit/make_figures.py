from pathlib import Path
import numpy as np
import plotly.graph_objects as go
from plotly.offline import get_plotlyjs
root = Path(__file__).parent
(root/'plotly.min.js').write_text(get_plotlyjs(), encoding='utf-8')
x=np.linspace(-6,6,241)
slopes=[.25,.5,1,2,4]
fig=go.Figure([go.Scatter(x=x,y=1/(1+np.exp(-a*x)),visible=a==1,name=str(a)) for a in slopes])
fig.update_layout(template='plotly_dark',margin=dict(l=45,r=20,t=30,b=65),sliders=[dict(active=2,steps=[dict(method='update',args=[{'visible':[b==a for b in slopes]}],label=str(a)) for a in slopes],currentvalue={'prefix':'Slope: '})])
fig.write_html(root/'activation.html',include_plotlyjs='plotly.min.js',config={'responsive':True},default_height='420px')
