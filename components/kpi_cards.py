import dash_bootstrap_components as dbc
from dash import html, dcc
import plotly.graph_objs as go
from plotly.subplots import make_subplots

def create_kpi_card(title, value, change, change_type="positive", icon="📊"):
    """Create a KPI card component"""
    
    # Determine color based on change type
    if change_type == "positive":
        color = "success"
        change_icon = "↗"
    elif change_type == "negative":
        color = "danger"
        change_icon = "↘"
    else:
        color = "secondary"
        change_icon = "→"
    
    return dbc.Card([
        dbc.CardBody([
            html.Div([
                html.Div([
                    html.H4(icon, className="mb-0"),
                ], className="text-end"),
                html.Div([
                    html.H3(value, className="mb-1 fw-bold"),
                    html.P(title, className="text-muted mb-0 small"),
                ])
            ], className="d-flex justify-content-between align-items-start"),
            html.Div([
                html.Span([
                    html.I(change_icon),
                    f" {change}"
                ], className=f"text-{color} small fw-bold")
            ], className="mt-2")
        ])
    ], className="h-100 shadow-sm")

def create_nps_gauge(value):
    """Create NPS gauge chart"""
    fig = go.Figure(go.Indicator(
        mode = "gauge+number+delta",
        value = value,
        domain = {'x': [0, 1], 'y': [0, 1]},
        title = {'text': "NPS Score"},
        delta = {'reference': 50},
        gauge = {
            'axis': {'range': [None, 100]},
            'bar': {'color': "darkblue"},
            'steps': [
                {'range': [0, 50], 'color': "lightgray"},
                {'range': [50, 70], 'color': "yellow"},
                {'range': [70, 100], 'color': "green"}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 90
            }
        }
    ))
    
    fig.update_layout(
        height=200,
        margin=dict(l=20, r=20, t=40, b=20),
        font=dict(size=12)
    )
    
    return dcc.Graph(figure=fig, config={'displayModeBar': False})

def create_csat_chart(csat_data):
    """Create CSAT distribution chart"""
    fig = go.Figure(data=[
        go.Bar(
            x=['1', '2', '3', '4', '5'],
            y=csat_data,
            marker_color=['#ff6b6b', '#ffd93d', '#6bcf7f', '#4ecdc4', '#45b7d1'],
            text=csat_data,
            textposition='auto',
        )
    ])
    
    fig.update_layout(
        title="CSAT Score Distribution",
        xaxis_title="Rating",
        yaxis_title="Count",
        height=200,
        margin=dict(l=40, r=20, t=40, b=40),
        showlegend=False
    )
    
    return dcc.Graph(figure=fig, config={'displayModeBar': False})

def create_delivery_status_chart(status_data):
    """Create delivery status pie chart"""
    fig = go.Figure(data=[go.Pie(
        labels=list(status_data.keys()),
        values=list(status_data.values()),
        hole=0.4,
        marker_colors=['#28a745', '#ffc107', '#dc3545', '#6c757d']
    )])
    
    fig.update_layout(
        title="Delivery Status Distribution",
        height=200,
        margin=dict(l=20, r=20, t=40, b=20),
        showlegend=True
    )
    
    return dcc.Graph(figure=fig, config={'displayModeBar': False})

def create_cost_trend_chart(cost_data):
    """Create cost trend line chart"""
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=cost_data['date'],
        y=cost_data['cost'],
        mode='lines+markers',
        name='Cost per Delivery',
        line=dict(color='#007bff', width=3),
        marker=dict(size=6)
    ))
    
    fig.update_layout(
        title="Cost per Delivery Trend",
        xaxis_title="Date",
        yaxis_title="Cost ($)",
        height=200,
        margin=dict(l=40, r=20, t=40, b=40),
        showlegend=False
    )
    
    return dcc.Graph(figure=fig, config={'displayModeBar': False})

def create_kpi_dashboard(nps_score, csat_data, status_data, cost_data, on_time_percentage, avg_cost):
    """Create the main KPI dashboard"""
    
    return dbc.Container([
        dbc.Row([
            dbc.Col([
                html.H2("Logistics KPI Dashboard", className="mb-4 text-center"),
                html.Hr()
            ])
        ]),
        
        # KPI Cards Row
        dbc.Row([
            dbc.Col([
                create_kpi_card(
                    "NPS Score",
                    f"{nps_score}",
                    "+5.2%",
                    "positive",
                    "📈"
                )
            ], width=3, className="mb-3"),
            dbc.Col([
                create_kpi_card(
                    "CSAT Score",
                    "4.2/5",
                    "+0.3",
                    "positive",
                    "😊"
                )
            ], width=3, className="mb-3"),
            dbc.Col([
                create_kpi_card(
                    "On-time Delivery",
                    f"{on_time_percentage}%",
                    "+2.1%",
                    "positive",
                    "⏰"
                )
            ], width=3, className="mb-3"),
            dbc.Col([
                create_kpi_card(
                    "Avg Cost/Delivery",
                    f"${avg_cost}",
                    "-$1.20",
                    "positive",
                    "💰"
                )
            ], width=3, className="mb-3"),
        ]),
        
        # Charts Row
        dbc.Row([
            dbc.Col([
                create_nps_gauge(nps_score)
            ], width=6, className="mb-3"),
            dbc.Col([
                create_csat_chart(csat_data)
            ], width=6, className="mb-3"),
        ]),
        
        dbc.Row([
            dbc.Col([
                create_delivery_status_chart(status_data)
            ], width=6, className="mb-3"),
            dbc.Col([
                create_cost_trend_chart(cost_data)
            ], width=6, className="mb-3"),
        ])
    ], fluid=True)
