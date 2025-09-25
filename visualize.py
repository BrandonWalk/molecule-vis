from pandas import DataFrame
import plotly.express as px
import plotly.graph_objects as go

from color import COLORS
from compound_data import get_cords_from_aid


def plot(compound_dictionary):
    xs,ys,zs=[],[],[]
    atoms=[]
    sizes=[]
    for atom in compound_dictionary["atoms"]:
        xs.append(atom["x"])
        ys.append(atom["y"])
        zs.append(atom["z"])
        atoms.append(atom["element"])
        sizes.append(1)

    # Create the 3D scatter plot using Plotly Express
    fig = px.scatter_3d(x=xs, y=ys, z=zs, color=atoms, color_discrete_map=COLORS, opacity=0.7, title='Molecule')
    
    for bond in compound_dictionary["bonds"]:
        start_cords = get_cords_from_aid(bond["aid1"], compound_dictionary)
        ends_cords = get_cords_from_aid(bond["aid2"], compound_dictionary)
        x_cords = [start_cords["x"], ends_cords["x"]]
        y_cords = [start_cords["y"], ends_cords["y"]]
        z_cords = [start_cords["z"], ends_cords["z"]]
        fig.add_trace(go.Scatter3d(
            x=x_cords,
            y=y_cords,
            z=z_cords,
            mode='lines',
            line=dict(
                color='white',
                width=2
            )
        ))

    fig.update_layout(
        paper_bgcolor="grey",
        scene=dict(
            xaxis=dict(showbackground=False,
                showgrid=False,
                zeroline=False,
                showticklabels=False,
                title=''),
            yaxis=dict(showbackground=False,
                showgrid=False,
                zeroline=False,
                showticklabels=False,
                title=''),
            zaxis=dict(showbackground=False,
                showgrid=False,
                zeroline=False,
                showticklabels=False,
                title='')
        ),
        showlegend=False
    )

    return fig
