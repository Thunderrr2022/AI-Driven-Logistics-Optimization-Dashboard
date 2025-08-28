import dash_bootstrap_components as dbc
from dash import html, dcc, Input, Output, State, callback
import plotly.graph_objs as go
import plotly.express as px
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

def create_route_optimization_interface():
    """Create the route optimization interface"""
    
    return dbc.Container([
        dbc.Row([
            dbc.Col([
                html.H2("AI Route Optimization", className="mb-4 text-center"),
                html.Hr()
            ])
        ]),
        
        # Input Section
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader("Route Parameters"),
                    dbc.CardBody([
                        dbc.Row([
                            dbc.Col([
                                dbc.Label("Start Location"),
                                dbc.Input(
                                    id="start-location",
                                    type="text",
                                    placeholder="Enter start location",
                                    value="Warehouse A"
                                )
                            ], width=6),
                            dbc.Col([
                                dbc.Label("End Location"),
                                dbc.Input(
                                    id="end-location",
                                    type="text",
                                    placeholder="Enter end location",
                                    value="Customer Zone B"
                                )
                            ], width=6)
                        ], className="mb-3"),
                        
                        dbc.Row([
                            dbc.Col([
                                dbc.Label("Number of Stops"),
                                dbc.Input(
                                    id="num-stops",
                                    type="number",
                                    min=1,
                                    max=20,
                                    value=5
                                )
                            ], width=4),
                            dbc.Col([
                                dbc.Label("Vehicle Type"),
                                dbc.Select(
                                    id="vehicle-type",
                                    options=[
                                        {"label": "Small Van", "value": "van"},
                                        {"label": "Truck", "value": "truck"},
                                        {"label": "Motorcycle", "value": "motorcycle"}
                                    ],
                                    value="van"
                                )
                            ], width=4),
                            dbc.Col([
                                dbc.Label("Priority"),
                                dbc.Select(
                                    id="optimization-priority",
                                    options=[
                                        {"label": "Time", "value": "time"},
                                        {"label": "Cost", "value": "cost"},
                                        {"label": "Distance", "value": "distance"}
                                    ],
                                    value="time"
                                )
                            ], width=4)
                        ], className="mb-3"),
                        
                        dbc.Button(
                            "Optimize Route",
                            id="optimize-btn",
                            color="primary",
                            className="w-100"
                        )
                    ])
                ])
            ], width=4, className="mb-4"),
            
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader("Current Conditions"),
                    dbc.CardBody([
                        dbc.Row([
                            dbc.Col([
                                html.H5("Weather", className="text-center"),
                                html.H3("☀️ Sunny", id="weather-display", className="text-center text-success")
                            ], width=3),
                            dbc.Col([
                                html.H5("Traffic", className="text-center"),
                                html.H3("🟡 Medium", id="traffic-display", className="text-center text-warning")
                            ], width=3),
                            dbc.Col([
                                html.H5("Fuel Price", className="text-center"),
                                html.H3("$3.45/gal", id="fuel-display", className="text-center text-info")
                            ], width=3),
                            dbc.Col([
                                html.H5("Demand", className="text-center"),
                                html.H3("📈 High", id="demand-display", className="text-center text-danger")
                            ], width=3)
                        ])
                    ])
                ])
            ], width=8, className="mb-4")
        ]),
        
        # Results Section
        dbc.Row([
            dbc.Col([
                html.Div(id="optimization-results")
            ])
        ])
    ], fluid=True)

def create_route_map(route_data):
    """Create an interactive route map"""
    
    # Generate sample route coordinates
    num_points = len(route_data)
    lats = np.linspace(40.7128, 40.7589, num_points) + np.random.normal(0, 0.01, num_points)
    lons = np.linspace(-74.0060, -73.9857, num_points) + np.random.normal(0, 0.01, num_points)
    
    fig = go.Figure()
    
    # Add route line
    fig.add_trace(go.Scattermapbox(
        lat=lats,
        lon=lons,
        mode='lines+markers',
        line=dict(width=3, color='red'),
        marker=dict(size=8, color='blue'),
        text=route_data['location'],
        hovertemplate='<b>%{text}</b><br>ETA: %{customdata}<extra></extra>',
        customdata=route_data['eta']
    ))
    
    fig.update_layout(
        mapbox=dict(
            style="open-street-map",
            center=dict(lat=40.7128, lon=-74.0060),
            zoom=10
        ),
        height=400,
        margin=dict(l=0, r=0, t=0, b=0)
    )
    
    return dcc.Graph(figure=fig, config={'displayModeBar': False})

def create_optimization_metrics(metrics):
    """Create optimization metrics display"""
    
    return dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H4("Total Distance", className="text-center"),
                    html.H2(f"{metrics['distance']:.1f} km", className="text-center text-primary")
                ])
            ])
        ], width=3),
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H4("Estimated Time", className="text-center"),
                    html.H2(f"{metrics['time']:.0f} min", className="text-center text-success")
                ])
            ])
        ], width=3),
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H4("Fuel Cost", className="text-center"),
                    html.H2(f"${metrics['fuel_cost']:.2f}", className="text-center text-warning")
                ])
            ])
        ], width=3),
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H4("Efficiency Score", className="text-center"),
                    html.H2(f"{metrics['efficiency']:.0f}%", className="text-center text-info")
                ])
            ])
        ], width=3)
    ], className="mb-4")

def create_route_table(route_data):
    """Create route details table"""
    
    return dbc.Card([
        dbc.CardHeader("Route Details"),
        dbc.CardBody([
            dbc.Table([
                html.Thead([
                    html.Tr([
                        html.Th("Stop"),
                        html.Th("Location"),
                        html.Th("ETA"),
                        html.Th("Distance"),
                        html.Th("Status")
                    ])
                ]),
                html.Tbody([
                    html.Tr([
                        html.Td(f"Stop {i+1}"),
                        html.Td(location),
                        html.Td(eta),
                        html.Td(f"{distance:.1f} km"),
                        html.Td(
                            dbc.Badge(
                                status,
                                color="success" if status == "Completed" else "warning"
                            )
                        )
                    ]) for i, (location, eta, distance, status) in enumerate(zip(
                        route_data['location'],
                        route_data['eta'],
                        route_data['distance'],
                        route_data['status']
                    ))
                ])
            ], bordered=True, hover=True, responsive=True)
        ])
    ])

def create_ai_insights(route_data, metrics):
    """Create AI-powered insights"""
    
    insights = [
        "🚀 Route optimized for minimal fuel consumption",
        "⏰ Estimated 15% time savings compared to standard route",
        "💰 Potential cost savings of $12.50 per delivery",
        "🌤️ Weather conditions favorable for delivery",
        "🚦 Traffic patterns suggest optimal departure time: 9:30 AM"
    ]
    
    return dbc.Card([
        dbc.CardHeader("AI Insights & Recommendations"),
        dbc.CardBody([
            html.Ul([
                html.Li(insight, className="mb-2") for insight in insights
            ]),
            html.Hr(),
            html.H6("Predictive Analytics:"),
            html.P([
                "Based on historical data analysis, this route has a ",
                html.Strong("92% success rate"),
                " with an average customer satisfaction score of ",
                html.Strong("4.6/5"),
                "."
            ])
        ])
    ])

def create_optimization_results(route_data, metrics):
    """Create the complete optimization results display"""
    
    return dbc.Container([
        dbc.Row([
            dbc.Col([
                html.H3("Optimized Route Results", className="mb-4 text-center")
            ])
        ]),
        
        # Metrics Cards
        create_optimization_metrics(metrics),
        
        # Route Map and Details
        dbc.Row([
            dbc.Col([
                create_route_map(route_data)
            ], width=8, className="mb-4"),
            dbc.Col([
                create_ai_insights(route_data, metrics)
            ], width=4, className="mb-4")
        ]),
        
        # Route Table
        dbc.Row([
            dbc.Col([
                create_route_table(route_data)
            ])
        ])
    ], fluid=True)

def generate_sample_route_data(num_stops):
    """Generate sample route data for demonstration"""
    
    locations = [
        "Warehouse A", "Downtown Hub", "Business District", "Residential Area",
        "Shopping Center", "Industrial Zone", "Airport", "Port Area",
        "University Campus", "Hospital District", "Tech Park", "Suburban Mall"
    ]
    
    route_data = {
        'location': ['Start'] + random.sample(locations, num_stops-1) + ['End'],
        'eta': [f"{i*15:02d}:{random.randint(0,59):02d}" for i in range(num_stops+1)],
        'distance': [round(random.uniform(2, 8), 1) for _ in range(num_stops+1)],
        'status': ['Completed'] + ['Pending'] * (num_stops-1) + ['Pending']
    }
    
    return route_data

def generate_sample_metrics():
    """Generate sample optimization metrics"""
    
    return {
        'distance': round(random.uniform(25, 75), 1),
        'time': round(random.uniform(45, 120)),
        'fuel_cost': round(random.uniform(15, 45), 2),
        'efficiency': round(random.uniform(75, 95))
    }

# Callback to handle route optimization
@callback(
    Output("optimization-results", "children"),
    Input("optimize-btn", "n_clicks"),
    State("num-stops", "value"),
    State("vehicle-type", "value"),
    State("optimization-priority", "value"),
    prevent_initial_call=True
)
def optimize_route(n_clicks, num_stops, vehicle_type, priority):
    """Handle route optimization button click"""
    
    if n_clicks is None:
        return ""
    
    # Generate sample data
    route_data = generate_sample_route_data(num_stops)
    metrics = generate_sample_metrics()
    
    # Adjust metrics based on vehicle type and priority
    if vehicle_type == "truck":
        metrics['fuel_cost'] *= 1.5
        metrics['time'] *= 1.2
    elif vehicle_type == "motorcycle":
        metrics['fuel_cost'] *= 0.6
        metrics['time'] *= 0.8
    
    if priority == "cost":
        metrics['fuel_cost'] *= 0.9
        metrics['time'] *= 1.1
    elif priority == "distance":
        metrics['distance'] *= 0.95
        metrics['fuel_cost'] *= 0.95
    
    return create_optimization_results(route_data, metrics)
