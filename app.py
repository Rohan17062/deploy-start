import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import dash
from dash import html, dcc
from dash.dependencies import Input,Output

# external CSS stylesheets
external_stylesheets = ['https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css']
indi=pd.read_csv('IndividualDetails.csv')
total_cases=indi.shape[0]
active_cases=indi[indi['current_status']=='Hospitalized'].shape[0]
recovered=indi[indi['current_status']=='Recovered'].shape[0]
deaths=indi[indi['current_status']=='Deceased'].shape[0]

options=[
    {'label':'All','value':'All'},
    {'label':'Hospitalized','value':'Hospitalized'},
    {'label':'Recovered','value':'Recovered'},
    {'label':'Deceased','value':'Deceased'}
]

rea=pd.read_csv('AgeGroupDetails.csv')
rea['Percen']=rea['Percentage'].str.replace('%','')
rea['Percen']=rea['Percen'].astype('float')
age_pie_fig = px.pie(rea,
                     values='Percen',
                     names='AgeGroup',
                     title='Case Distribution by Age Group')

temp=pd.read_csv('covid_19_india.csv')
line_fig=px.line(temp,x='Date',y='Confirmed',title='Date by date cases')








app = dash.Dash(__name__, external_stylesheets=external_stylesheets)
server=app.server

app.layout=html.Div([
    html.H2('Corona pandemic',style={'textAlign':'center','color':'white'}),
    html.Div([
        html.Div([
            html.Div([
                html.Div([
                    html.H3('Total Cases',style={'color':'white'}),
                    html.H2(total_cases,style={'color':'white'})
                ],className='card-body')
            ],className='card bg-danger')
        ],className='col-md-4'),
        html.Div([
            html.Div([
                html.Div([
                    html.H3('Active Cases',style={'color':'white'}),
                    html.H2(active_cases,style={'color':'white'})
                ],className='card-body')
            ],className='card bg-info')
        ],className='col-md-3'),
        html.Div([
            html.Div([
                html.Div([
                    html.H3('Recovered',style={'color':'white'}),
                    html.H2(recovered,style={'color':'white'})
                ],className='card-body')
            ],className='card bg-warning')
        ],className='col-md-3'),
        html.Div([
            html.Div([
                html.Div([
                    html.H3('Deaths',style={'color':'white'}),
                    html.H2(deaths,style={'color':'white'})
                ],className='card-body')
            ],className='card bg-success')
        ],className='col-md-3')
    ],className='row'),
    html.Div([
        html.Div([
            html.Div([dcc.Graph(id='age_pie_chart',figure=age_pie_fig)],className='card')
        ],className='col-md-6'),
        html.Div([html.Div([dcc.Graph(id='line plot',figure=line_fig)],className='card')],className='col-md-6')
    ],className='row'),
    html.Div([
        html.Div([
            html.Div([
                dcc.Dropdown(id='picker',options=options,value='All'),
                dcc.Graph(id='bar')
            ],className='card')
        ],className='col-md-12')
    ],className='row')
],className='container')

@app.callback(Output('bar','figure'),[Input('picker','value')])
def update_graph(type):

    if type=='All':
        patient = indi['detected_state'].value_counts().reset_index()
        return {'data':[go.Bar(x=patient['detected_state'],y=patient['count'])],
                'layout':go.Layout(title='State total count')}
    else:
        npat=indi[indi['current_status']==type]
        pbar=npat['detected_state'].value_counts().reset_index()
        return {'data':[go.Bar(x=pbar['detected_state'],y=pbar['count'])],
                'layout':go.Layout(title='State count')}





if __name__ == '__main__':
    app.run(debug=True,port=8051)

