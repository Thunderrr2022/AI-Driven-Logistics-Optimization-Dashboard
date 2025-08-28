# Quick Start Guide

## 🚀 Get Started in 5 Minutes

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Dashboard
```bash
python app.py
```

### 3. Open Your Browser
Navigate to: `http://localhost:8050`

That's it! 🎉

## 📊 What You'll See

### KPI Dashboard
- **NPS Score**: Customer satisfaction metric
- **CSAT Score**: Overall satisfaction rating  
- **On-time Delivery %**: Percentage of successful deliveries
- **Cost per Delivery**: Average delivery cost

### Analytics Dashboard
- Delivery trends over time
- Driver performance analysis
- Geographic distribution
- Cost analysis
- Weather impact analysis
- Time-based delivery patterns

### Route Optimization
- AI-powered route suggestions
- Real-time traffic and weather considerations
- Cost optimization algorithms
- Interactive route maps

## 🔧 Advanced Setup (Optional)

### Database Setup
If you want to use MySQL instead of sample data:

1. Install MySQL
2. Copy `env_example.txt` to `.env`
3. Edit `.env` with your database credentials
4. Run: `python database/setup.py`

### Demo Features
Run the demo to see all features in action:
```bash
python demo.py
```

## 📁 Project Structure

```
ai/
├── app.py                 # Main application
├── demo.py               # Feature demonstration
├── setup.py              # Setup script
├── requirements.txt      # Dependencies
├── README.md            # Full documentation
├── database/            # Database models & setup
├── components/          # Dashboard components
├── utils/               # Utilities & ML models
└── assets/              # CSS styles
```

## 🎯 Key Features

- ✅ **Real-time KPI Monitoring**
- ✅ **Interactive Visualizations**
- ✅ **AI Route Optimization**
- ✅ **Predictive Analytics**
- ✅ **Responsive Design**
- ✅ **Sample Data Generation**

## 🆘 Troubleshooting

### Common Issues

**Port already in use:**
```bash
python app.py --port 8051
```

**Missing dependencies:**
```bash
pip install --upgrade -r requirements.txt
```

**Database connection issues:**
- Check your `.env` file
- Ensure MySQL is running
- Or use sample data (default)

### Need Help?

1. Check the full `README.md`
2. Run `python demo.py` to test features
3. Check console output for error messages

## 🚀 Next Steps

- Customize the dashboard for your needs
- Connect to real data sources
- Deploy to production
- Add more ML models

---

**Built with ❤️ using Dash, Python, and AI**
