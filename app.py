import dash
from dash import html, dcc, Input, Output, callback
import dash_bootstrap_components as dbc
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import os
from dotenv import load_dotenv

# Import custom components
from components.kpi_cards import create_kpi_dashboard
from components.charts import create_analytics_dashboard
from components.route_optimizer import create_route_optimization_interface
from utils.data_generator import LogisticsDataGenerator
from utils.ml_models import LogisticsPredictor, RouteOptimizer

# Load environment variables
load_dotenv()

# Initialize the Dash app
app = dash.Dash(
    __name__,
    external_stylesheets=[
        dbc.themes.BOOTSTRAP,
        "https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css"
    ],
    suppress_callback_exceptions=True
)

app.title = "AI-Driven Logistics Optimization Dashboard"

# Initialize data generator
data_generator = LogisticsDataGenerator()

# Generate sample data
def generate_dashboard_data():
    """Generate sample data for the dashboard"""
    
    # Generate delivery data
    delivery_data = data_generator.generate_real_time_delivery_data(200)
    
    # Generate feedback data
    feedback_data = data_generator.generate_customer_feedback_data(delivery_data)
    
    # Generate route data
    route_data = data_generator.generate_route_optimization_data(100)
    
    # Calculate KPI metrics
    kpi_metrics = data_generator.generate_kpi_metrics(delivery_data, feedback_data)
    
    return {
        'delivery_data': delivery_data,
        'feedback_data': feedback_data,
        'route_data': route_data,
        'kpi_metrics': kpi_metrics
    }

# Generate initial data
dashboard_data = generate_dashboard_data()

# Create navigation bar
def create_navbar():
    """Create the navigation bar"""
    return dbc.Navbar(
        dbc.Container([
            dbc.NavbarBrand([
                html.I(className="fas fa-truck me-2"),
                "Logistics AI Dashboard"
            ], className="navbar-brand"),
            
            dbc.Nav([
                dbc.NavItem(dbc.NavLink("KPI Dashboard", href="#", id="nav-kpi", className="nav-link")),
                dbc.NavItem(dbc.NavLink("Analytics", href="#", id="nav-analytics", className="nav-link")),
                dbc.NavItem(dbc.NavLink("Route Optimization", href="#", id="nav-route", className="nav-link")),
            ], className="ms-auto"),
            
            dbc.NavItem([
                html.Span([
                    html.I(className="fas fa-circle text-success me-1"),
                    "Live"
                ], className="text-muted small")
            ])
        ]),
        color="white",
        className="shadow-sm"
    )

# Create dashboard header
def create_header():
    """Create the dashboard header"""
    return html.Div([
        dbc.Container([
            dbc.Row([
                dbc.Col([
                    html.H1("AI-Driven Logistics Optimization", className="text-gradient"),
                    html.P("Real-time monitoring and intelligent route optimization for modern logistics", className="lead")
                ], className="text-center")
            ])
        ])
    ], className="dashboard-header")

# Create main layout
app.layout = dbc.Container([
    # Navigation
    create_navbar(),
    
    # Header
    create_header(),
    
    # Content area
    html.Div(id="page-content", className="mt-4"),
    
    # Footer
    html.Footer([
        dbc.Container([
            dbc.Row([
                dbc.Col([
                    html.P([
                        "© 2024 AI Logistics Dashboard. Built with ",
                        html.I(className="fas fa-heart text-danger"),
                        " using Dash and Python."
                    ], className="text-center text-muted mb-0")
                ])
            ])
        ])
    ], className="mt-5 py-3 border-top")
], fluid=True, className="px-0")

# Callback to handle navigation
@callback(
    Output("page-content", "children"),
    [Input("nav-kpi", "n_clicks"),
     Input("nav-analytics", "n_clicks"),
     Input("nav-route", "n_clicks")]
)
def update_page_content(kpi_clicks, analytics_clicks, route_clicks):
    """Update page content based on navigation"""
    
    ctx = dash.callback_context
    if not ctx.triggered:
        # Default to KPI dashboard
        return create_kpi_page()
    
    button_id = ctx.triggered[0]['prop_id'].split('.')[0]
    
    if button_id == "nav-kpi":
        return create_kpi_page()
    elif button_id == "nav-analytics":
        return create_analytics_page()
    elif button_id == "nav-route":
        return create_route_page()
    else:
        return create_kpi_page()

def create_kpi_page():
    """Create the KPI dashboard page"""
    
    metrics = dashboard_data['kpi_metrics']
    
    return create_kpi_dashboard(
        nps_score=metrics['nps_score'],
        csat_data=metrics['csat_data'],
        status_data=metrics['status_data'],
        cost_data=metrics['cost_data'],
        on_time_percentage=metrics['on_time_percentage'],
        avg_cost=metrics['avg_cost']
    )

def create_analytics_page():
    """Create the analytics page"""
    
    delivery_data = dashboard_data['delivery_data']
    route_data = dashboard_data['route_data']
    
    return create_analytics_dashboard(
        delivery_data=delivery_data,
        driver_data=route_data,
        location_data=delivery_data,
        cost_data=delivery_data,
        weather_data=delivery_data,
        time_data=delivery_data
    )

def create_route_page():
    """Create the route optimization page"""
    
    return create_route_optimization_interface()

# Callback to update data periodically
@callback(
    Output("page-content", "children", allow_duplicate=True),
    Input("interval-component", "n_intervals"),
    prevent_initial_call=True
)
def update_data(n_intervals):
    """Update dashboard data periodically"""
    
    global dashboard_data
    dashboard_data = generate_dashboard_data()
    
    # Return current page content
    return create_kpi_page()

# Add interval component for real-time updates
app.layout.children.append(
    dcc.Interval(
        id='interval-component',
        interval=30*1000,  # Update every 30 seconds
        n_intervals=0
    )
)

# Create a simple data table component
def create_data_table(data, title="Data Table"):
    """Create a data table component"""
    
    return dbc.Card([
        dbc.CardHeader(title),
        dbc.CardBody([
            dash_table.DataTable(
                id=f'table-{title.lower().replace(" ", "-")}',
                columns=[{"name": i, "id": i} for i in data.columns],
                data=data.head(10).to_dict('records'),
                style_table={'overflowX': 'auto'},
                style_cell={'textAlign': 'left', 'padding': '10px'},
                style_header={
                    'backgroundColor': 'rgb(230, 230, 230)',
                    'fontWeight': 'bold'
                },
                style_data_conditional=[
                    {
                        'if': {'row_index': 'odd'},
                        'backgroundColor': 'rgb(248, 248, 248)'
                    }
                ],
                page_size=10
            )
        ])
    ], className="mb-4")

# Add some additional callbacks for interactivity
@callback(
    Output("weather-display", "children"),
    Output("traffic-display", "children"),
    Output("fuel-display", "children"),
    Output("demand-display", "children"),
    Input("interval-component", "n_intervals")
)
def update_conditions(n_intervals):
    """Update current conditions"""
    
    weather_conditions = ["☀️ Sunny", "🌧️ Rainy", "☁️ Cloudy", "❄️ Snowy", "🌫️ Foggy"]
    traffic_conditions = ["🟢 Low", "🟡 Medium", "🟠 High", "🔴 Severe"]
    fuel_prices = ["$3.25/gal", "$3.45/gal", "$3.65/gal", "$3.85/gal"]
    demand_levels = ["📈 High", "📊 Medium", "📉 Low"]
    
    return (
        random.choice(weather_conditions),
        random.choice(traffic_conditions),
        random.choice(fuel_prices),
        random.choice(demand_levels)
    )

# Error handling
@app.server.errorhandler(404)
def not_found(error):
    return "Page not found", 404

@app.server.errorhandler(500)
def internal_error(error):
    return "Internal server error", 500

# Run the app
if __name__ == '__main__':
    import os
    
    # Get configuration from environment variables
    debug = os.getenv('DEBUG', 'True').lower() == 'true'
    host = os.getenv('HOST', '0.0.0.0')
    port = int(os.getenv('PORT', 8050))
    
    print("🚀 Starting AI-Driven Logistics Optimization Dashboard...")
    print(f"📍 Server will be available at: http://{host}:{port}")
    print("📊 Dashboard features:")
    print("   • Real-time KPI monitoring")
    print("   • Interactive analytics charts")
    print("   • AI-powered route optimization")
    print("   • Predictive analytics")
    print("   • Responsive design")
    
    app.run_server(
        debug=debug,
        host=host,
        port=port
    )
