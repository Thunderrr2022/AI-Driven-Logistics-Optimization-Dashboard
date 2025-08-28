import dash_bootstrap_components as dbc
from dash import html, dcc
import plotly.graph_objs as go
import plotly.express as px
from plotly.subplots import make_subplots
import pandas as pd

def create_delivery_trends_chart(delivery_data):
    """Create delivery trends over time chart"""
    fig = make_subplots(
        rows=2, cols=1,
        subplot_titles=('Daily Deliveries', 'Delivery Status Over Time'),
        vertical_spacing=0.1,
        row_heights=[0.6, 0.4]
    )
    
    # Daily deliveries line chart
    daily_deliveries = delivery_data.groupby(delivery_data['pickup_time'].dt.date).size()
    
    fig.add_trace(
        go.Scatter(
            x=daily_deliveries.index,
            y=daily_deliveries.values,
            mode='lines+markers',
            name='Daily Deliveries',
            line=dict(color='#007bff', width=3)
        ),
        row=1, col=1
    )
    
    # Status distribution over time
    status_over_time = delivery_data.groupby([
        delivery_data['pickup_time'].dt.date, 'status'
    ]).size().unstack(fill_value=0)
    
    for status in status_over_time.columns:
        fig.add_trace(
            go.Bar(
                x=status_over_time.index,
                y=status_over_time[status],
                name=status.title(),
                opacity=0.7
            ),
            row=2, col=1
        )
    
    fig.update_layout(
        title="Delivery Trends Analysis",
        height=500,
        showlegend=True,
        barmode='stack'
    )
    
    return dcc.Graph(figure=fig)

def create_driver_performance_chart(driver_data):
    """Create driver performance comparison chart"""
    fig = make_subplots(
        rows=1, cols=2,
        subplot_titles=('Deliveries per Driver', 'Average Efficiency Score'),
        specs=[[{"type": "bar"}, {"type": "scatter"}]]
    )
    
    # Deliveries per driver
    deliveries_per_driver = driver_data.groupby('driver_id').size().sort_values(ascending=True)
    
    fig.add_trace(
        go.Bar(
            y=deliveries_per_driver.index,
            x=deliveries_per_driver.values,
            orientation='h',
            name='Deliveries',
            marker_color='#28a745'
        ),
        row=1, col=1
    )
    
    # Efficiency vs deliveries scatter
    efficiency_data = driver_data.groupby('driver_id').agg({
        'efficiency_score': 'mean',
        'delivery_id': 'count'
    }).reset_index()
    
    fig.add_trace(
        go.Scatter(
            x=efficiency_data['delivery_id'],
            y=efficiency_data['efficiency_score'],
            mode='markers+text',
            text=efficiency_data['driver_id'],
            textposition="top center",
            name='Efficiency vs Deliveries',
            marker=dict(size=10, color='#dc3545')
        ),
        row=1, col=2
    )
    
    fig.update_layout(
        title="Driver Performance Analysis",
        height=400,
        showlegend=False
    )
    
    return dcc.Graph(figure=fig)

def create_geographic_distribution_chart(location_data):
    """Create geographic distribution heatmap"""
    # Create sample geographic data
    locations = location_data['pickup_location'].value_counts().head(20)
    
    fig = go.Figure(data=go.Bar(
        x=locations.values,
        y=locations.index,
        orientation='h',
        marker=dict(
            color=locations.values,
            colorscale='Viridis',
            showscale=True
        )
    ))
    
    fig.update_layout(
        title="Top Pickup Locations",
        xaxis_title="Number of Pickups",
        yaxis_title="Location",
        height=500,
        showlegend=False
    )
    
    return dcc.Graph(figure=fig)

def create_cost_analysis_chart(cost_data):
    """Create cost analysis chart"""
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=(
            'Cost Distribution', 'Cost by Distance',
            'Cost by Weather', 'Cost by Traffic Level'
        ),
        specs=[[{"type": "histogram"}, {"type": "scatter"}],
               [{"type": "box"}, {"type": "box"}]]
    )
    
    # Cost distribution histogram
    fig.add_trace(
        go.Histogram(
            x=cost_data['cost'],
            nbinsx=20,
            name='Cost Distribution',
            marker_color='#007bff'
        ),
        row=1, col=1
    )
    
    # Cost vs distance scatter
    fig.add_trace(
        go.Scatter(
            x=cost_data['distance_km'],
            y=cost_data['cost'],
            mode='markers',
            name='Cost vs Distance',
            marker=dict(color='#28a745', size=6)
        ),
        row=1, col=2
    )
    
    # Cost by weather box plot
    for weather in cost_data['weather_condition'].unique():
        weather_data = cost_data[cost_data['weather_condition'] == weather]['cost']
        fig.add_trace(
            go.Box(
                y=weather_data,
                name=weather.title(),
                boxpoints='outliers'
            ),
            row=2, col=1
        )
    
    # Cost by traffic box plot
    for traffic in cost_data['traffic_level'].unique():
        traffic_data = cost_data[cost_data['traffic_level'] == traffic]['cost']
        fig.add_trace(
            go.Box(
                y=traffic_data,
                name=traffic.title(),
                boxpoints='outliers'
            ),
            row=2, col=2
        )
    
    fig.update_layout(
        title="Cost Analysis Dashboard",
        height=600,
        showlegend=False
    )
    
    return dcc.Graph(figure=fig)

def create_weather_impact_chart(weather_data):
    """Create weather impact analysis chart"""
    fig = make_subplots(
        rows=1, cols=2,
        subplot_titles=('Delivery Success by Weather', 'Average Cost by Weather'),
        specs=[[{"type": "bar"}, {"type": "bar"}]]
    )
    
    # Success rate by weather
    weather_success = weather_data.groupby('weather_condition').agg({
        'status': lambda x: (x == 'completed').mean() * 100
    }).reset_index()
    
    fig.add_trace(
        go.Bar(
            x=weather_success['weather_condition'],
            y=weather_success['status'],
            name='Success Rate (%)',
            marker_color='#28a745'
        ),
        row=1, col=1
    )
    
    # Average cost by weather
    weather_cost = weather_data.groupby('weather_condition')['cost'].mean().reset_index()
    
    fig.add_trace(
        go.Bar(
            x=weather_cost['weather_condition'],
            y=weather_cost['cost'],
            name='Average Cost ($)',
            marker_color='#dc3545'
        ),
        row=1, col=2
    )
    
    fig.update_layout(
        title="Weather Impact Analysis",
        height=400,
        showlegend=False
    )
    
    return dcc.Graph(figure=fig)

def create_time_analysis_chart(time_data):
    """Create time-based analysis chart"""
    fig = make_subplots(
        rows=2, cols=1,
        subplot_titles=('Deliveries by Hour', 'Deliveries by Day of Week'),
        vertical_spacing=0.1
    )
    
    # Deliveries by hour
    hourly_deliveries = time_data.groupby(time_data['pickup_time'].dt.hour).size()
    
    fig.add_trace(
        go.Bar(
            x=hourly_deliveries.index,
            y=hourly_deliveries.values,
            name='Deliveries by Hour',
            marker_color='#007bff'
        ),
        row=1, col=1
    )
    
    # Deliveries by day of week
    daily_deliveries = time_data.groupby(time_data['pickup_time'].dt.day_name()).size()
    day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    daily_deliveries = daily_deliveries.reindex(day_order)
    
    fig.add_trace(
        go.Bar(
            x=daily_deliveries.index,
            y=daily_deliveries.values,
            name='Deliveries by Day',
            marker_color='#28a745'
        ),
        row=2, col=1
    )
    
    fig.update_layout(
        title="Time-based Delivery Analysis",
        height=500,
        showlegend=False
    )
    
    return dcc.Graph(figure=fig)

def create_analytics_dashboard(delivery_data, driver_data, location_data, cost_data, weather_data, time_data):
    """Create the main analytics dashboard"""
    
    return dbc.Container([
        dbc.Row([
            dbc.Col([
                html.H2("Logistics Analytics Dashboard", className="mb-4 text-center"),
                html.Hr()
            ])
        ]),
        
        # Delivery Trends
        dbc.Row([
            dbc.Col([
                create_delivery_trends_chart(delivery_data)
            ], className="mb-4")
        ]),
        
        # Driver Performance and Geographic Distribution
        dbc.Row([
            dbc.Col([
                create_driver_performance_chart(driver_data)
            ], width=6, className="mb-4"),
            dbc.Col([
                create_geographic_distribution_chart(location_data)
            ], width=6, className="mb-4"),
        ]),
        
        # Cost Analysis
        dbc.Row([
            dbc.Col([
                create_cost_analysis_chart(cost_data)
            ], className="mb-4")
        ]),
        
        # Weather Impact and Time Analysis
        dbc.Row([
            dbc.Col([
                create_weather_impact_chart(weather_data)
            ], width=6, className="mb-4"),
            dbc.Col([
                create_time_analysis_chart(time_data)
            ], width=6, className="mb-4"),
        ])
    ], fluid=True)
