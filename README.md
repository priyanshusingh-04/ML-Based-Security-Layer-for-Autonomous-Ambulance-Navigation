# 🚑 ML-Based Security Layer for Autonomous Ambulance Navigation

### AI-Powered CI/CD Pipeline Threat Detection & Secure Navigation

An intelligent security monitoring system designed to identify potentially compromised CI/CD pipelines and demonstrate their impact on autonomous ambulance navigation.

The project uses a **Machine Learning-based Random Forest classifier** to analyze pipeline activity, identify suspicious patterns, and classify deployments based on their security status. It also demonstrates how a compromised pipeline could result in unauthorized ambulance route redirection.

---

## 🎯 Problem Statement

Autonomous ambulance systems rely on software and navigation algorithms to reach emergency destinations safely. However, a compromised CI/CD pipeline could introduce malicious code into the navigation software, potentially causing unauthorized route changes.

This project addresses the problem by introducing an ML-based security layer that monitors CI/CD pipeline activities and detects potential security threats before deployment.

## ✨ Key Features

- **ML-Based Threat Detection:** Uses a trained Random Forest model to classify pipeline activity.
- **20 Security Parameters:** Analyzes build activity, commits, authentication failures, dependency changes, deployment activity, and other security indicators.
- **Deployment Security Assessment:** Identifies pipeline activity as Normal or Compromised.
- **Risk Analysis:** Displays model confidence and compromise probability.
- **Deployment Control Simulation:** Demonstrates deployment approval or blocking based on the prediction.
- **Emergency Route Visualization:** Calculates and displays intended and simulated compromised routes.
- **Interactive Dashboard:** Provides a Streamlit-based interface for security analysis and route monitoring.

## 🧠 Machine Learning Approach

The system uses a **Random Forest Classifier** trained to identify potentially malicious CI/CD pipeline activity.

### Input Features

The model analyzes 20 parameters:

| Category | Parameters |
|---|---|
| Build Activity | Build duration, commit frequency, failed builds |
| Code Changes | Code changes, files modified |
| Deployment | Deployment frequency, target changes |
| Authentication | Authentication failures, privilege changes |
| Pipeline Security | Configuration changes, security scan failures |
| Artifact Security | Artifact modification, unsigned artifacts |
| Network Activity | Network connections, data transfer |
| Threat Indicators | Unknown IP, suspicious dependencies, after-hours commits |
| Recovery | Rollback count |

### Prediction Categories

- **NORMAL:** No significant compromise detected.
- **COMPROMISED:** Potential malicious pipeline activity detected.

## 🗺️ Navigation Simulation

The application demonstrates two navigation scenarios:

- **Intended Route:** The route towards the user-defined emergency destination.
- **Simulated Compromised Route:** An alternative route representing a hypothetical unauthorized redirection.

The application uses OpenStreetMap road network data and graph-based shortest-path algorithms to calculate and visualize the routes.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Scikit-learn | Machine Learning and prediction |
| Random Forest | Threat classification |
| Pandas | Data processing |
| NumPy | Numerical computations |
| Streamlit | Interactive dashboard |
| NetworkX | Graph-based route calculation |
| OSMnx | OpenStreetMap road network data |
| Folium | Interactive map visualization |

## 📂 Project Structure

```text
ML-BasedSecurity-LayerForAutonomousAmbulanceNavigation/
│
├── app.py              # Main Streamlit application
├── app2.py             # Alternative/previous application implementation
├── check_model.py      # Model and scaler inspection utility
│
├── model.pkl           # Trained Random Forest model
├── scaler.pkl          # Feature scaling object
│
├── requirements.txt    # Python dependencies
│
└── cache/              # Cached application data
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Bikram-57/ML-BasedSecurity-LayerForAutonomousAmbulanceNavigation.git
```

### 2. Navigate to the Project Directory

```bash
cd ML-BasedSecurity-LayerForAutonomousAmbulanceNavigation
```

### 3. Create a Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/macOS:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

If the application reports missing dependencies, install the complete application stack:

```bash
pip install streamlit pandas numpy scikit-learn networkx osmnx folium streamlit-folium
```

### 5. Run the Application

```bash
streamlit run app.py
```

The application will open in your default browser.

## 🚀 How to Use

1. Launch the Streamlit application.
2. Enter an emergency destination within the Siliguri demonstration area.
3. Provide the CI/CD pipeline security parameters.
4. Click **Analyze Deployment**.
5. Review the predicted security status, model confidence, and compromise risk.
6. Calculate the emergency route.
7. Compare the intended route with the simulated compromised route.

## 🔍 Project Objectives

- Explore the application of Machine Learning in cybersecurity.
- Detect potentially malicious activities within CI/CD pipelines.
- Demonstrate the importance of deployment security.
- Understand the security implications of autonomous navigation systems.
- Visualize the potential impact of compromised software on emergency response systems.

## ⚠️ Limitations and Disclaimer

This project is an academic prototype developed for demonstration and research purposes.

- The model's predictions depend on the quality and representativeness of its training data.
- Route manipulation is simulated and does not control a real ambulance.
- Navigation data is retrieved from OpenStreetMap services.
- The system is not validated for real-world medical or emergency deployment.
- Model confidence should not be interpreted as a guarantee of security.

**This application must not be used as a production-grade cybersecurity or autonomous ambulance navigation system.**

## 🎓 Project Context

Developed as part of the **6X Innovate Hackathon**.

**Theme:** Compromised CI/CD Pipeline Pushing Malicious Code to an Autonomous Ambulance Navigation Unit.

---

⭐ If you find this project interesting, consider giving the repository a star!

