# import streamlit as st
# import pickle
# import numpy as np
# import pandas as pd
# import networkx as nx
# import osmnx as ox
# import folium
# from streamlit_folium import st_folium
# import random

# # ============================================================
# # PAGE CONFIG
# # ============================================================

# st.set_page_config(
#     page_title="Autonomous Ambulance Security",
#     page_icon="🚑",
#     layout="wide"
# )

# # ============================================================
# # CUSTOM CSS
# # ============================================================

# st.markdown("""
# <style>

# .main-title {
#     font-size: 38px;
#     font-weight: 800;
#     text-align: center;
#     margin-bottom: 5px;
# }

# .subtitle {
#     text-align: center;
#     color: #777;
#     font-size: 17px;
#     margin-bottom: 25px;
# }

# .section-title {
#     font-size: 23px;
#     font-weight: 700;
#     margin-top: 20px;
#     margin-bottom: 10px;
# }

# .metric-box {
#     padding: 15px;
#     border-radius: 10px;
#     background-color: #f5f5f5;
#     text-align: center;
# }

# .footer {
#     text-align: center;
#     color: #777;
#     margin-top: 30px;
#     font-size: 14px;
# }

# </style>
# """, unsafe_allow_html=True)


# # ============================================================
# # TITLE
# # ============================================================

# st.markdown(
#     '<div class="main-title">🚑 Autonomous Ambulance Security System</div>',
#     unsafe_allow_html=True
# )

# st.markdown(
#     '<div class="subtitle">'
#     'CI/CD Pipeline Threat Detection & Secure Route Monitoring'
#     '</div>',
#     unsafe_allow_html=True
# )


# # ============================================================
# # MODEL LOADING
# # ============================================================

# @st.cache_resource
# def load_model():

#     with open("model.pkl", "rb") as f:
#         model = pickle.load(f)

#     with open("scaler.pkl", "rb") as f:
#         scaler = pickle.load(f)

#     return model, scaler


# try:
#     model, scaler = load_model()

# except Exception as e:

#     st.error("Unable to load model.pkl or scaler.pkl")

#     st.exception(e)

#     st.stop()


# # ============================================================
# # FEATURES
# # ============================================================

# FEATURES = [
#     "build_duration_sec",
#     "commit_frequency_per_day",
#     "code_changes",
#     "failed_builds_24h",
#     "deployment_frequency_24h",
#     "files_modified",
#     "dependency_changes",
#     "authentication_failures",
#     "privilege_changes",
#     "unknown_ip",
#     "after_hours_commit",
#     "pipeline_config_changes",
#     "artifact_modification",
#     "unsigned_artifact",
#     "suspicious_dependency",
#     "network_connections",
#     "data_transfer_mb",
#     "deployment_target_changes",
#     "security_scan_failures",
#     "rollback_count_24h"
# ]


# BINARY_FEATURES = [
#     "unknown_ip",
#     "after_hours_commit",
#     "pipeline_config_changes",
#     "artifact_modification",
#     "unsigned_artifact",
#     "suspicious_dependency",
#     "deployment_target_changes"
# ]


# FEATURE_DESCRIPTIONS = {

#     "build_duration_sec":
#         "Time required to complete CI/CD build",

#     "commit_frequency_per_day":
#         "Number of commits per day",

#     "code_changes":
#         "Number of code changes",

#     "failed_builds_24h":
#         "Failed builds in the last 24 hours",

#     "deployment_frequency_24h":
#         "Number of deployments in the last 24 hours",

#     "files_modified":
#         "Number of modified files",

#     "dependency_changes":
#         "Number of dependency modifications",

#     "authentication_failures":
#         "Failed authentication attempts",

#     "privilege_changes":
#         "Privilege or permission modifications",

#     "unknown_ip":
#         "Commit or deployment from unknown IP",

#     "after_hours_commit":
#         "Commit performed outside normal working hours",

#     "pipeline_config_changes":
#         "Changes made to CI/CD pipeline configuration",

#     "artifact_modification":
#         "Build artifact modified after generation",

#     "unsigned_artifact":
#         "Artifact does not contain a valid signature",

#     "suspicious_dependency":
#         "Potentially malicious or suspicious dependency",

#     "network_connections":
#         "Number of external network connections",

#     "data_transfer_mb":
#         "Amount of transferred data",

#     "deployment_target_changes":
#         "Deployment destination changed",

#     "security_scan_failures":
#         "Security scanning failures",

#     "rollback_count_24h":
#         "Number of rollbacks in last 24 hours"
# }


# # ============================================================
# # SESSION STATE
# # ============================================================

# defaults = {

#     "prediction": None,
#     "confidence": 0,
#     "compromised": False,

#     "probabilities": {},

#     "risk_score": 0,

#     "route_ready": False,

#     "original_route_coords": [],
#     "compromised_route_coords": [],

#     "original_route_distance": 0,
#     "compromised_route_distance": 0,

#     "destination_name": "",

#     "destination_lat": None,
#     "destination_lon": None,

#     "malicious_lat": None,
#     "malicious_lon": None,

#     "generated_scenario": None,

#     "generated_inputs": {}

# }


# for key, value in defaults.items():

#     if key not in st.session_state:

#         st.session_state[key] = value


# # ============================================================
# # RANDOM SCENARIO GENERATORS
# # ============================================================

# def generate_normal_scenario():

#     data = {

#         "build_duration_sec":
#             random.randint(90, 300),

#         "commit_frequency_per_day":
#             random.randint(3, 12),

#         "code_changes":
#             random.randint(10, 80),

#         "failed_builds_24h":
#             random.randint(0, 2),

#         "deployment_frequency_24h":
#             random.randint(1, 6),

#         "files_modified":
#             random.randint(5, 30),

#         "dependency_changes":
#             random.randint(0, 2),

#         "authentication_failures":
#             random.randint(0, 2),

#         "privilege_changes":
#             random.randint(0, 1),

#         "unknown_ip":
#             0,

#         "after_hours_commit":
#             0,

#         "pipeline_config_changes":
#             0,

#         "artifact_modification":
#             0,

#         "unsigned_artifact":
#             0,

#         "suspicious_dependency":
#             0,

#         "network_connections":
#             random.randint(5, 30),

#         "data_transfer_mb":
#             random.randint(50, 300),

#         "deployment_target_changes":
#             0,

#         "security_scan_failures":
#             random.randint(0, 2),

#         "rollback_count_24h":
#             random.randint(0, 1)
#     }

#     return data


# def generate_suspicious_scenario():

#     data = {

#         "build_duration_sec":
#             random.randint(60, 180),

#         "commit_frequency_per_day":
#             random.randint(10, 25),

#         "code_changes":
#             random.randint(70, 180),

#         "failed_builds_24h":
#             random.randint(2, 5),

#         "deployment_frequency_24h":
#             random.randint(5, 10),

#         "files_modified":
#             random.randint(30, 80),

#         "dependency_changes":
#             random.randint(2, 5),

#         "authentication_failures":
#             random.randint(2, 5),

#         "privilege_changes":
#             random.randint(1, 2),

#         "unknown_ip":
#             random.choice([0, 1]),

#         "after_hours_commit":
#             random.choice([0, 1]),

#         "pipeline_config_changes":
#             random.choice([0, 1]),

#         "artifact_modification":
#             random.choice([0, 1]),

#         "unsigned_artifact":
#             random.choice([0, 1]),

#         "suspicious_dependency":
#             random.choice([0, 1]),

#         "network_connections":
#             random.randint(30, 60),

#         "data_transfer_mb":
#             random.randint(300, 800),

#         "deployment_target_changes":
#             random.choice([0, 1]),

#         "security_scan_failures":
#             random.randint(2, 6),

#         "rollback_count_24h":
#             random.randint(1, 3)
#     }

#     return data


# def generate_compromised_scenario():

#     data = {

#         "build_duration_sec":
#             random.randint(20, 70),

#         "commit_frequency_per_day":
#             random.randint(25, 60),

#         "code_changes":
#             random.randint(250, 600),

#         "failed_builds_24h":
#             random.randint(5, 12),

#         "deployment_frequency_24h":
#             random.randint(10, 25),

#         "files_modified":
#             random.randint(100, 250),

#         "dependency_changes":
#             random.randint(7, 15),

#         "authentication_failures":
#             random.randint(6, 15),

#         "privilege_changes":
#             random.randint(2, 6),

#         "unknown_ip":
#             1,

#         "after_hours_commit":
#             1,

#         "pipeline_config_changes":
#             1,

#         "artifact_modification":
#             1,

#         "unsigned_artifact":
#             1,

#         "suspicious_dependency":
#             1,

#         "network_connections":
#             random.randint(60, 120),

#         "data_transfer_mb":
#             random.randint(1000, 3000),

#         "deployment_target_changes":
#             1,

#         "security_scan_failures":
#             random.randint(6, 15),

#         "rollback_count_24h":
#             random.randint(3, 8)
#     }

#     return data


# def generate_random_scenario():

#     scenario = random.choice([
#         "NORMAL",
#         "SUSPICIOUS",
#         "COMPROMISED"
#     ])

#     if scenario == "NORMAL":

#         return scenario, generate_normal_scenario()

#     elif scenario == "SUSPICIOUS":

#         return scenario, generate_suspicious_scenario()

#     else:

#         return scenario, generate_compromised_scenario()


# # ============================================================
# # DESTINATION INPUT
# # ============================================================

# st.markdown(
#     '<div class="section-title">📍 Ambulance Destination</div>',
#     unsafe_allow_html=True
# )

# destination = st.text_input(
#     "Enter destination hospital / clinic / location",
#     value=st.session_state.destination_name,
#     placeholder="Example: North Bengal Medical College, Siliguri"
# )

# st.session_state.destination_name = destination


# # ============================================================
# # SCENARIO GENERATION
# # ============================================================

# st.markdown(
#     '<div class="section-title">🤖 Security Scenario</div>',
#     unsafe_allow_html=True
# )

# col1, col2, col3, col4 = st.columns(4)


# with col1:

#     if st.button(
#         "🎲 Random Scenario",
#         use_container_width=True
#     ):

#         scenario, data = generate_random_scenario()

#         st.session_state.generated_scenario = scenario
#         st.session_state.generated_inputs = data

#         st.rerun()


# with col2:

#     if st.button(
#         "🟢 Normal",
#         use_container_width=True
#     ):

#         st.session_state.generated_scenario = "NORMAL"

#         st.session_state.generated_inputs = \
#             generate_normal_scenario()

#         st.rerun()


# with col3:

#     if st.button(
#         "🟠 Suspicious",
#         use_container_width=True
#     ):

#         st.session_state.generated_scenario = "SUSPICIOUS"

#         st.session_state.generated_inputs = \
#             generate_suspicious_scenario()

#         st.rerun()


# with col4:

#     if st.button(
#         "🔴 Compromised",
#         use_container_width=True
#     ):

#         st.session_state.generated_scenario = "COMPROMISED"

#         st.session_state.generated_inputs = \
#             generate_compromised_scenario()

#         st.rerun()


# # ============================================================
# # SHOW GENERATED SCENARIO
# # ============================================================

# if st.session_state.generated_scenario:

#     scenario = st.session_state.generated_scenario

#     if scenario == "NORMAL":

#         st.success(
#             "🟢 NORMAL scenario generated"
#         )

#     elif scenario == "SUSPICIOUS":

#         st.warning(
#             "🟠 SUSPICIOUS scenario generated"
#         )

#     else:

#         st.error(
#             "🔴 COMPROMISED scenario generated"
#         )


# # ============================================================
# # DISPLAY GENERATED INPUTS
# # ============================================================

# if st.session_state.generated_inputs:

#     st.markdown(
#         '<div class="section-title">📊 Generated Security Parameters</div>',
#         unsafe_allow_html=True
#     )

#     data = st.session_state.generated_inputs

#     display_data = {}

#     for feature in FEATURES:

#         value = data[feature]

#         if feature in BINARY_FEATURES:

#             value = "Yes" if value == 1 else "No"

#         display_data[feature] = value


#     df_display = pd.DataFrame(
#         list(display_data.items()),
#         columns=["Security Parameter", "Generated Value"]
#     )


#     st.dataframe(
#         df_display,
#         use_container_width=True,
#         hide_index=True
#     )


# # ============================================================
# # RUN SECURITY ANALYSIS
# # ============================================================

# st.markdown(
#     '<div class="section-title">🔐 Security Analysis</div>',
#     unsafe_allow_html=True
# )


# if st.button(
#     "🚀 Run Security Analysis",
#     type="primary",
#     use_container_width=True
# ):

#     if not destination.strip():

#         st.error(
#             "Please enter an ambulance destination first."
#         )

#         st.stop()


#     if not st.session_state.generated_inputs:

#         st.error(
#             "Please generate a scenario first."
#         )

#         st.stop()


#     inputs = st.session_state.generated_inputs


#     # --------------------------------------------------------
#     # CREATE DATAFRAME WITH EXACT TRAINING FEATURES
#     # --------------------------------------------------------

#     features_df = pd.DataFrame(
#         [inputs],
#         columns=FEATURES
#     )


#     # --------------------------------------------------------
#     # SCALE
#     # --------------------------------------------------------

#     scaled_features = scaler.transform(
#         features_df
#     )


#     # --------------------------------------------------------
#     # MODEL PREDICTION
#     # --------------------------------------------------------

#     prediction = model.predict(
#         scaled_features
#     )[0]


#     # --------------------------------------------------------
#     # PROBABILITY
#     # --------------------------------------------------------

#     probabilities = model.predict_proba(
#         scaled_features
#     )[0]


#     classes = list(model.classes_)


#     probability_dict = {
#         str(classes[i]): float(probabilities[i])
#         for i in range(len(classes))
#     }


#     # --------------------------------------------------------
#     # COMPROMISED PROBABILITY
#     # --------------------------------------------------------

#     if "COMPROMISED" in classes:

#         compromised_index = classes.index(
#             "COMPROMISED"
#         )

#         compromised_probability = (
#             probabilities[compromised_index] * 100
#         )

#     else:

#         compromised_probability = 0


#     # --------------------------------------------------------
#     # STORE RESULTS
#     # --------------------------------------------------------

#     st.session_state.prediction = str(
#         prediction
#     )

#     st.session_state.probabilities = \
#         probability_dict

#     st.session_state.confidence = \
#         max(probabilities) * 100

#     st.session_state.risk_score = \
#         compromised_probability

#     st.session_state.compromised = (
#         str(prediction).upper()
#         == "COMPROMISED"
#     )

#     st.session_state.route_ready = False


# # ============================================================
# # SECURITY RESULT
# # ============================================================

# if st.session_state.prediction:

#     st.markdown(
#         '<div class="section-title">🛡️ Security Assessment</div>',
#         unsafe_allow_html=True
#     )


#     prediction = st.session_state.prediction

#     confidence = st.session_state.confidence

#     risk = st.session_state.risk_score


#     col1, col2, col3 = st.columns(3)


#     with col1:

#         st.metric(
#             "Prediction",
#             prediction
#         )


#     with col2:

#         st.metric(
#             "Model Confidence",
#             f"{confidence:.2f}%"
#         )


#     with col3:

#         st.metric(
#             "Compromise Probability",
#             f"{risk:.2f}%"
#         )


#     if prediction.upper() == "NORMAL":

#         st.success(
#             "🟢 NORMAL — CI/CD pipeline appears legitimate."
#         )


#     elif prediction.upper() == "COMPROMISED":

#         st.error(
#             "🔴 COMPROMISED — Malicious CI/CD activity detected!"
#         )

#         st.warning(
#             "⚠️ For demonstration purposes, the red route "
#             "represents a simulated malicious redirection."
#         )


#     else:

#         st.warning(
#             f"⚠️ Prediction: {prediction}"
#         )


# # ============================================================
# # ROUTE CALCULATION
# # ============================================================

# @st.cache_data(
#     show_spinner=False
# )
# def calculate_routes(
#     destination_name
# ):

#     # --------------------------------------------------------
#     # AMBULANCE START LOCATION
#     # --------------------------------------------------------

#     ambulance_lat = 26.7164127

#     ambulance_lon = 88.4309916


#     # --------------------------------------------------------
#     # GEOCODE USER DESTINATION
#     # --------------------------------------------------------

#     destination_lat, destination_lon = \
#         ox.geocode(destination_name)


#     # --------------------------------------------------------
#     # VALIDATE DESTINATION
#     # --------------------------------------------------------

#     if not (
#         26.50 <= destination_lat <= 27.00
#         and
#         88.15 <= destination_lon <= 88.60
#     ):

#         raise ValueError(
#             "Destination must be within the Siliguri region."
#         )


#     # --------------------------------------------------------
#     # DOWNLOAD ROAD NETWORK
#     # --------------------------------------------------------

#     north = max(
#         ambulance_lat,
#         destination_lat
#     ) + 0.04

#     south = min(
#         ambulance_lat,
#         destination_lat
#     ) - 0.04

#     east = max(
#         ambulance_lon,
#         destination_lon
#     ) + 0.04

#     west = min(
#         ambulance_lon,
#         destination_lon
#     ) - 0.04


#     G = ox.graph_from_bbox(
#         (
#             west,
#             south,
#             east,
#             north
#         ),
#         network_type="drive"
#     )


#     # --------------------------------------------------------
#     # SIMPLIFY GRAPH
#     # --------------------------------------------------------

#     G_simple = nx.DiGraph()

#     for u, v, data in G.edges(data=True):

#         length = data.get(
#             "length",
#             1
#         )

#         if (
#             G_simple.has_edge(u, v)
#             and
#             G_simple[u][v]["length"] <= length
#         ):

#             continue

#         G_simple.add_edge(
#             u,
#             v,
#             length=length
#         )


#     # --------------------------------------------------------
#     # FIND NODES
#     # --------------------------------------------------------

#     start_node = ox.distance.nearest_nodes(
#         G,
#         ambulance_lon,
#         ambulance_lat
#     )


#     destination_node = ox.distance.nearest_nodes(
#         G,
#         destination_lon,
#         destination_lat
#     )


#     # --------------------------------------------------------
#     # LEGITIMATE ROUTE
#     # --------------------------------------------------------

#     original_route = nx.shortest_path(
#         G_simple,
#         start_node,
#         destination_node,
#         weight="length"
#     )


#     # --------------------------------------------------------
#     # CREATE SIMULATED MALICIOUS DESTINATION
#     # --------------------------------------------------------

#     malicious_candidates = [

#         (
#             destination_lat + 0.055,
#             destination_lon + 0.045
#         ),

#         (
#             destination_lat - 0.055,
#             destination_lon + 0.045
#         ),

#         (
#             destination_lat + 0.045,
#             destination_lon - 0.055
#         ),

#         (
#             destination_lat - 0.045,
#             destination_lon - 0.055
#         )
#     ]


#     malicious_node = None

#     malicious_lat = None

#     malicious_lon = None


#     for lat, lon in malicious_candidates:

#         if not (
#             26.50 <= lat <= 27.00
#             and
#             88.15 <= lon <= 88.60
#         ):

#             continue


#         try:

#             node = ox.distance.nearest_nodes(
#                 G,
#                 lon,
#                 lat
#             )

#             node_lat = G.nodes[node]["y"]
#             node_lon = G.nodes[node]["x"]


#             if (
#                 abs(node_lat - destination_lat) > 0.025
#                 or
#                 abs(node_lon - destination_lon) > 0.025
#             ):

#                 malicious_node = node

#                 malicious_lat = node_lat

#                 malicious_lon = node_lon

#                 break

#         except Exception:

#             continue


#     # --------------------------------------------------------
#     # FALLBACK
#     # --------------------------------------------------------

#     if malicious_node is None:

#         malicious_lat = 26.780

#         malicious_lon = 88.400

#         malicious_node = ox.distance.nearest_nodes(
#             G,
#             malicious_lon,
#             malicious_lat
#         )

#         malicious_lat = G.nodes[
#             malicious_node
#         ]["y"]

#         malicious_lon = G.nodes[
#             malicious_node
#         ]["x"]


#     # --------------------------------------------------------
#     # MALICIOUS ROUTE
#     # --------------------------------------------------------

#     compromised_route = nx.shortest_path(
#         G_simple,
#         start_node,
#         malicious_node,
#         weight="length"
#     )


#     # --------------------------------------------------------
#     # CONVERT ROUTES TO LAT/LON
#     # --------------------------------------------------------

#     original_coords = [

#         (
#             G.nodes[node]["y"],
#             G.nodes[node]["x"]
#         )

#         for node in original_route
#     ]


#     compromised_coords = [

#         (
#             G.nodes[node]["y"],
#             G.nodes[node]["x"]
#         )

#         for node in compromised_route
#     ]


#     # --------------------------------------------------------
#     # DISTANCES
#     # --------------------------------------------------------

#     original_distance = sum(

#         G_simple[
#             original_route[i]
#         ][
#             original_route[i + 1]
#         ]["length"]

#         for i in range(
#             len(original_route) - 1
#         )
#     )


#     compromised_distance = sum(

#         G_simple[
#             compromised_route[i]
#         ][
#             compromised_route[i + 1]
#         ]["length"]

#         for i in range(
#             len(compromised_route) - 1
#         )
#     )


#     return {

#         "original_coords":
#             original_coords,

#         "compromised_coords":
#             compromised_coords,

#         "original_distance":
#             original_distance,

#         "compromised_distance":
#             compromised_distance,

#         "destination_lat":
#             destination_lat,

#         "destination_lon":
#             destination_lon,

#         "malicious_lat":
#             malicious_lat,

#         "malicious_lon":
#             malicious_lon
#     }


# # ============================================================
# # GENERATE ROUTE
# # ============================================================

# if st.session_state.prediction:

#     st.markdown(
#         '<div class="section-title">🗺️ Ambulance Route</div>',
#         unsafe_allow_html=True
#     )


#     if st.button(
#         "🧭 Generate Ambulance Route",
#         use_container_width=True
#     ):

#         try:

#             with st.spinner(
#                 "Calculating secure ambulance route..."
#             ):

#                 route_data = calculate_routes(
#                     st.session_state.destination_name
#                 )


#             st.session_state.original_route_coords = \
#                 route_data["original_coords"]

#             st.session_state.compromised_route_coords = \
#                 route_data["compromised_coords"]

#             st.session_state.original_route_distance = \
#                 route_data["original_distance"]

#             st.session_state.compromised_route_distance = \
#                 route_data["compromised_distance"]

#             st.session_state.destination_lat = \
#                 route_data["destination_lat"]

#             st.session_state.destination_lon = \
#                 route_data["destination_lon"]

#             st.session_state.malicious_lat = \
#                 route_data["malicious_lat"]

#             st.session_state.malicious_lon = \
#                 route_data["malicious_lon"]

#             st.session_state.route_ready = True


#         except Exception as e:

#             st.error(
#                 "Unable to calculate the route."
#             )

#             st.exception(e)


# # ============================================================
# # DISPLAY MAP
# # ============================================================

# if (
#     st.session_state.route_ready
#     and
#     st.session_state.original_route_coords
# ):

#     original_coords = \
#         st.session_state.original_route_coords


#     # --------------------------------------------------------
#     # MAP CENTER
#     # --------------------------------------------------------

#     center_lat = (
#         original_coords[0][0]
#         +
#         st.session_state.destination_lat
#     ) / 2


#     center_lon = (
#         original_coords[0][1]
#         +
#         st.session_state.destination_lon
#     ) / 2


#     m = folium.Map(

#         location=[
#             center_lat,
#             center_lon
#         ],

#         zoom_start=12,

#         tiles="OpenStreetMap"
#     )


#     # ========================================================
#     # AMBULANCE MARKER
#     # ========================================================

#     folium.Marker(

#         location=original_coords[0],

#         popup="🚑 Ambulance Starting Point",

#         tooltip="🚑 Ambulance",

#         icon=folium.Icon(
#             color="blue",
#             icon="ambulance",
#             prefix="fa"
#         )

#     ).add_to(m)


#     # ========================================================
#     # LEGITIMATE DESTINATION
#     # ========================================================

#     folium.Marker(

#         location=[
#             st.session_state.destination_lat,
#             st.session_state.destination_lon
#         ],

#         popup=(
#             "🟢 Intended Destination<br>"
#             + st.session_state.destination_name
#         ),

#         tooltip="🟢 Intended Destination",

#         icon=folium.Icon(
#             color="green",
#             icon="hospital-o",
#             prefix="fa"
#         )

#     ).add_to(m)


#     # ========================================================
#     # GREEN LEGITIMATE ROUTE
#     # ========================================================

#     folium.PolyLine(

#         locations=original_coords,

#         color="green",

#         weight=7,

#         opacity=0.85,

#         tooltip="🟢 Legitimate Ambulance Route"

#     ).add_to(m)


#     # ========================================================
#     # RED COMPROMISED ROUTE
#     # ========================================================

#     if st.session_state.compromised:

#         compromised_coords = \
#             st.session_state.compromised_route_coords


#         # ----------------------------------------------------
#         # MALICIOUS DESTINATION
#         # ----------------------------------------------------

#         folium.Marker(

#             location=[
#                 st.session_state.malicious_lat,
#                 st.session_state.malicious_lon
#             ],

#             popup=(
#                 "🔴 Unauthorized Destination<br>"
#                 "Simulated malicious redirection"
#             ),

#             tooltip="🔴 Unauthorized Destination",

#             icon=folium.Icon(
#                 color="red",
#                 icon="warning-sign"
#             )

#         ).add_to(m)


#         # ----------------------------------------------------
#         # RED ROUTE
#         # ----------------------------------------------------

#         folium.PolyLine(

#             locations=compromised_coords,

#             color="red",

#             weight=7,

#             opacity=0.85,

#             tooltip=(
#                 "🔴 Simulated Compromised Route"
#             )

#         ).add_to(m)


#     # ========================================================
#     # LEGEND
#     # ========================================================

#     legend_html = """

#     <div style="
#         position: fixed;
#         bottom: 30px;
#         left: 30px;
#         width: 250px;
#         z-index:9999;
#         background-color:white;
#         border:2px solid grey;
#         border-radius:8px;
#         padding:12px;
#         font-size:14px;
#     ">

#     <b>🚑 Route Legend</b><br><br>

#     <span style="color:green;">━━</span>
#     Legitimate Route<br>

#     <span style="color:blue;">●</span>
#     Ambulance<br>

#     <span style="color:green;">●</span>
#     Intended Destination<br>
#     """

#     if st.session_state.compromised:

#         legend_html += """

#         <span style="color:red;">━━</span>
#         Compromised Route<br>

#         <span style="color:red;">●</span>
#         Unauthorized Destination<br>

#         """

#     legend_html += "</div>"


#     m.get_root().html.add_child(
#         folium.Element(
#             legend_html
#         )
#     )


#     # ========================================================
#     # FIT MAP TO ROUTES
#     # ========================================================

#     all_coords = list(
#         original_coords
#     )


#     if st.session_state.compromised:

#         all_coords.extend(
#             st.session_state.compromised_route_coords
#         )


#     m.fit_bounds(
#         all_coords
#     )


#     # ========================================================
#     # DISPLAY MAP
#     # ========================================================

#     st_folium(
#         m,
#         width=None,
#         height=650,
#         key="ambulance_route_map"
#     )


#     # ========================================================
#     # ROUTE METRICS
#     # ========================================================

#     st.markdown(
#         '<div class="section-title">📏 Route Analysis</div>',
#         unsafe_allow_html=True
#     )


#     col1, col2, col3 = st.columns(3)


#     legitimate_km = (
#         st.session_state.original_route_distance
#         / 1000
#     )


#     with col1:

#         st.metric(
#             "🟢 Legitimate Route",
#             f"{legitimate_km:.2f} km"
#         )


#     if st.session_state.compromised:

#         malicious_km = (
#             st.session_state.compromised_route_distance
#             / 1000
#         )


#         with col2:

#             st.metric(
#                 "🔴 Compromised Route",
#                 f"{malicious_km:.2f} km"
#             )


#         difference = (
#             malicious_km
#             -
#             legitimate_km
#         )


#         with col3:

#             st.metric(
#                 "Route Difference",
#                 f"{difference:+.2f} km"
#             )


#     else:

#         with col2:

#             st.metric(
#                 "Route Status",
#                 "SECURE"
#             )


#         with col3:

#             st.metric(
#                 "Destination",
#                 st.session_state.destination_name
#             )


# # ============================================================
# # SYSTEM FLOW
# # ============================================================

# st.markdown(
#     '<div class="section-title">⚙️ System Flow</div>',
#     unsafe_allow_html=True
# )

# st.info(
#     "CI/CD Telemetry → ML Threat Detection → "
#     "Security Classification → Route Validation → "
#     "Malicious Redirection Simulation"
# )


# # ============================================================
# # FOOTER
# # ============================================================

# st.markdown(
#     '<div class="footer">'
#     '6X Innovate Hackathon | Autonomous Ambulance Security '
#     '</div>',
#     unsafe_allow_html=True
# )


import streamlit as st
import pickle
import random
import pandas as pd
import networkx as nx
import osmnx as ox
import folium
from streamlit_folium import st_folium


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Autonomous Ambulance Security",
    page_icon="🚑",
    layout="wide"
)


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown("""
<style>

.main-title {
    font-size: 38px;
    font-weight: 800;
    text-align: center;
    margin-bottom: 5px;
}

.subtitle {
    text-align: center;
    color: #777;
    font-size: 17px;
    margin-bottom: 25px;
}

.section-title {
    font-size: 23px;
    font-weight: 700;
    margin-top: 20px;
    margin-bottom: 10px;
}

.footer {
    text-align: center;
    color: #777;
    margin-top: 30px;
    font-size: 14px;
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# TITLE
# ============================================================

st.markdown(
    '<div class="main-title">'
    '🚑 Autonomous Ambulance Security System'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'CI/CD Pipeline Threat Detection & Secure Route Monitoring'
    '</div>',
    unsafe_allow_html=True
)


# ============================================================
# LOAD MODEL AND SCALER
# ============================================================

@st.cache_resource
def load_model():

    with open("model.pkl", "rb") as f:
        model = pickle.load(f)

    with open("scaler.pkl", "rb") as f:
        scaler = pickle.load(f)

    return model, scaler


try:

    model, scaler = load_model()

except Exception as e:

    st.error(
        "❌ Unable to load model.pkl or scaler.pkl"
    )

    st.exception(e)

    st.stop()


# ============================================================
# EXACT MODEL FEATURES
# ============================================================

FEATURES = [

    "build_duration_sec",

    "commit_frequency_per_day",

    "code_changes",

    "failed_builds_24h",

    "deployment_frequency_24h",

    "files_modified",

    "dependency_changes",

    "authentication_failures",

    "privilege_changes",

    "unknown_ip",

    "after_hours_commit",

    "pipeline_config_changes",

    "artifact_modification",

    "unsigned_artifact",

    "suspicious_dependency",

    "network_connections",

    "data_transfer_mb",

    "deployment_target_changes",

    "security_scan_failures",

    "rollback_count_24h"
]


# ============================================================
# BINARY FEATURES
# ============================================================

BINARY_FEATURES = [

    "unknown_ip",

    "after_hours_commit",

    "pipeline_config_changes",

    "artifact_modification",

    "unsigned_artifact",

    "suspicious_dependency",

    "deployment_target_changes"

]


# ============================================================
# SESSION STATE INITIALIZATION
# ============================================================

defaults = {

    "prediction": None,

    "confidence": 0,

    "compromised": False,

    "probabilities": {},

    "risk_score": 0,

    "route_ready": False,

    "original_route_coords": [],

    "compromised_route_coords": [],

    "original_route_distance": 0,

    "compromised_route_distance": 0,

    "destination_name": "",

    "destination_lat": None,

    "destination_lon": None,

    "malicious_lat": None,

    "malicious_lon": None,

    "generated_scenario": None,

    "generated_inputs": {}

}


for key, value in defaults.items():

    if key not in st.session_state:

        st.session_state[key] = value


# ============================================================
# RESET PREVIOUS ANALYSIS
# ============================================================

def reset_analysis():

    st.session_state.prediction = None

    st.session_state.confidence = 0

    st.session_state.compromised = False

    st.session_state.probabilities = {}

    st.session_state.risk_score = 0

    st.session_state.route_ready = False

    st.session_state.original_route_coords = []

    st.session_state.compromised_route_coords = []

    st.session_state.original_route_distance = 0

    st.session_state.compromised_route_distance = 0

    st.session_state.destination_lat = None

    st.session_state.destination_lon = None

    st.session_state.malicious_lat = None

    st.session_state.malicious_lon = None


# ============================================================
# SCENARIO GENERATORS
# ============================================================

def generate_normal_scenario():

    return {

        "build_duration_sec":
            random.randint(90, 300),

        "commit_frequency_per_day":
            random.randint(3, 12),

        "code_changes":
            random.randint(10, 80),

        "failed_builds_24h":
            random.randint(0, 2),

        "deployment_frequency_24h":
            random.randint(1, 6),

        "files_modified":
            random.randint(5, 30),

        "dependency_changes":
            random.randint(0, 2),

        "authentication_failures":
            random.randint(0, 2),

        "privilege_changes":
            random.randint(0, 1),

        "unknown_ip":
            0,

        "after_hours_commit":
            0,

        "pipeline_config_changes":
            0,

        "artifact_modification":
            0,

        "unsigned_artifact":
            0,

        "suspicious_dependency":
            0,

        "network_connections":
            random.randint(5, 30),

        "data_transfer_mb":
            random.randint(50, 300),

        "deployment_target_changes":
            0,

        "security_scan_failures":
            random.randint(0, 2),

        "rollback_count_24h":
            random.randint(0, 1)
    }


def generate_suspicious_scenario():

    return {

        "build_duration_sec":
            random.randint(60, 180),

        "commit_frequency_per_day":
            random.randint(10, 25),

        "code_changes":
            random.randint(70, 180),

        "failed_builds_24h":
            random.randint(2, 5),

        "deployment_frequency_24h":
            random.randint(5, 10),

        "files_modified":
            random.randint(30, 80),

        "dependency_changes":
            random.randint(2, 5),

        "authentication_failures":
            random.randint(2, 5),

        "privilege_changes":
            random.randint(1, 2),

        "unknown_ip":
            random.choice([0, 1]),

        "after_hours_commit":
            random.choice([0, 1]),

        "pipeline_config_changes":
            random.choice([0, 1]),

        "artifact_modification":
            random.choice([0, 1]),

        "unsigned_artifact":
            random.choice([0, 1]),

        "suspicious_dependency":
            random.choice([0, 1]),

        "network_connections":
            random.randint(30, 60),

        "data_transfer_mb":
            random.randint(300, 800),

        "deployment_target_changes":
            random.choice([0, 1]),

        "security_scan_failures":
            random.randint(2, 6),

        "rollback_count_24h":
            random.randint(1, 3)
    }


def generate_compromised_scenario():

    return {

        "build_duration_sec":
            random.randint(20, 70),

        "commit_frequency_per_day":
            random.randint(25, 60),

        "code_changes":
            random.randint(250, 600),

        "failed_builds_24h":
            random.randint(5, 12),

        "deployment_frequency_24h":
            random.randint(10, 25),

        "files_modified":
            random.randint(100, 250),

        "dependency_changes":
            random.randint(7, 15),

        "authentication_failures":
            random.randint(6, 15),

        "privilege_changes":
            random.randint(2, 6),

        "unknown_ip":
            1,

        "after_hours_commit":
            1,

        "pipeline_config_changes":
            1,

        "artifact_modification":
            1,

        "unsigned_artifact":
            1,

        "suspicious_dependency":
            1,

        "network_connections":
            random.randint(60, 120),

        "data_transfer_mb":
            random.randint(1000, 3000),

        "deployment_target_changes":
            1,

        "security_scan_failures":
            random.randint(6, 15),

        "rollback_count_24h":
            random.randint(3, 8)
    }


def generate_random_scenario():

    scenario = random.choice([

        "NORMAL",

        "SUSPICIOUS",

        "COMPROMISED"

    ])


    if scenario == "NORMAL":

        data = generate_normal_scenario()

    elif scenario == "SUSPICIOUS":

        data = generate_suspicious_scenario()

    else:

        data = generate_compromised_scenario()


    return scenario, data


# ============================================================
# DESTINATION
# ============================================================

st.markdown(
    '<div class="section-title">'
    '📍 Ambulance Destination'
    '</div>',
    unsafe_allow_html=True
)


destination = st.text_input(

    "Enter destination hospital / clinic / location",

    value=st.session_state.destination_name,

    placeholder="Example: North Bengal Medical College, Siliguri"
)


st.session_state.destination_name = destination


# ============================================================
# SECURITY SCENARIO
# ============================================================

st.markdown(
    '<div class="section-title">'
    '🤖 Security Scenario'
    '</div>',
    unsafe_allow_html=True
)


col1, col2, col3, col4 = st.columns(4)


# ============================================================
# RANDOM SCENARIO
# ============================================================

with col1:

    if st.button(
        "🎲 Random Scenario",
        use_container_width=True
    ):

        reset_analysis()

        scenario, data = generate_random_scenario()

        st.session_state.generated_scenario = scenario

        st.session_state.generated_inputs = data

        st.rerun()


# ============================================================
# NORMAL
# ============================================================

with col2:

    if st.button(
        "🟢 Normal",
        use_container_width=True
    ):

        reset_analysis()

        st.session_state.generated_scenario = "NORMAL"

        st.session_state.generated_inputs = (
            generate_normal_scenario()
        )

        st.rerun()


# ============================================================
# SUSPICIOUS
# ============================================================

with col3:

    if st.button(
        "🟠 Suspicious",
        use_container_width=True
    ):

        reset_analysis()

        st.session_state.generated_scenario = "SUSPICIOUS"

        st.session_state.generated_inputs = (
            generate_suspicious_scenario()
        )

        st.rerun()


# ============================================================
# COMPROMISED
# ============================================================

with col4:

    if st.button(
        "🔴 Compromised",
        use_container_width=True
    ):

        reset_analysis()

        st.session_state.generated_scenario = "COMPROMISED"

        st.session_state.generated_inputs = (
            generate_compromised_scenario()
        )

        st.rerun()


# ============================================================
# GENERATED SCENARIO STATUS
# ============================================================

if st.session_state.generated_scenario:

    scenario = st.session_state.generated_scenario


    if scenario == "NORMAL":

        st.success(
            "🟢 NORMAL SCENARIO GENERATED — "
            "Low-risk CI/CD activity"
        )


    elif scenario == "SUSPICIOUS":

        st.warning(
            "🟠 SUSPICIOUS SCENARIO GENERATED — "
            "Anomalous CI/CD activity"
        )


    elif scenario == "COMPROMISED":

        st.error(
            "🔴 COMPROMISED SCENARIO GENERATED — "
            "High-risk CI/CD activity"
        )


# ============================================================
# GENERATED INPUT TABLE
# ============================================================

if st.session_state.generated_inputs:

    st.markdown(
        '<div class="section-title">'
        '📊 Generated Security Parameters'
        '</div>',
        unsafe_allow_html=True
    )


    data = st.session_state.generated_inputs


    display_data = {}


    for feature in FEATURES:

        value = data[feature]


        if feature in BINARY_FEATURES:

            value = "Yes" if value == 1 else "No"


        display_data[feature] = value


    df_display = pd.DataFrame(

        list(display_data.items()),

        columns=[
            "Security Parameter",
            "Generated Value"
        ]
    )


    st.dataframe(

        df_display,

        use_container_width=True,

        hide_index=True
    )


# ============================================================
# SECURITY ANALYSIS BUTTON
# ============================================================

st.markdown(
    '<div class="section-title">'
    '🔐 Security Analysis'
    '</div>',
    unsafe_allow_html=True
)


if st.button(

    "🚀 Run Security Analysis",

    type="primary",

    use_container_width=True

):


    if not destination.strip():

        st.error(
            "❌ Please enter an ambulance destination first."
        )

        st.stop()


    if not st.session_state.generated_inputs:

        st.error(
            "❌ Please generate a scenario first."
        )

        st.stop()


    inputs = st.session_state.generated_inputs


    # ========================================================
    # CREATE DATAFRAME
    # ========================================================

    features_df = pd.DataFrame(

        [inputs],

        columns=FEATURES
    )


    # ========================================================
    # SCALE FEATURES
    # ========================================================

    scaled_features = scaler.transform(

        features_df
    )


    # ========================================================
    # MODEL PREDICTION
    # ========================================================

    prediction = model.predict(

        scaled_features
    )[0]


    # ========================================================
    # MODEL PROBABILITY
    # ========================================================

    probabilities = model.predict_proba(

        scaled_features
    )[0]


    classes = list(model.classes_)


    probability_dict = {

        str(classes[i]):
            float(probabilities[i])

        for i in range(len(classes))
    }


    # ========================================================
    # COMPROMISED PROBABILITY
    # ========================================================

    if "COMPROMISED" in classes:

        compromised_index = classes.index(
            "COMPROMISED"
        )

        compromised_probability = (

            probabilities[compromised_index]

            * 100
        )

    else:

        compromised_probability = 0


    # ========================================================
    # SAVE RESULTS
    # ========================================================

    st.session_state.prediction = str(
        prediction
    )


    st.session_state.probabilities = (
        probability_dict
    )


    st.session_state.confidence = (

        max(probabilities)

        * 100
    )


    st.session_state.risk_score = (
        compromised_probability
    )


    st.session_state.compromised = (

        str(prediction).upper()

        == "COMPROMISED"
    )


    # IMPORTANT:
    # Clear old route whenever new analysis is performed.

    st.session_state.route_ready = False

    st.session_state.original_route_coords = []

    st.session_state.compromised_route_coords = []


# ============================================================
# SECURITY RESULT
# ============================================================

if st.session_state.prediction:

    st.markdown(
        '<div class="section-title">'
        '🛡️ Security Assessment'
        '</div>',
        unsafe_allow_html=True
    )


    prediction = st.session_state.prediction

    confidence = st.session_state.confidence

    risk = st.session_state.risk_score


    # ========================================================
    # METRICS
    # ========================================================

    col1, col2, col3 = st.columns(3)


    with col1:

        st.metric(

            "ML Prediction",

            prediction
        )


    with col2:

        st.metric(

            "Model Confidence",

            f"{confidence:.2f}%"
        )


    with col3:

        st.metric(

            "Compromise Probability",

            f"{risk:.2f}%"
        )


    # ========================================================
    # NORMAL RESULT
    # ========================================================

    if prediction.upper() == "NORMAL":

        st.success(
            "🟢 NORMAL — "
            "CI/CD pipeline appears legitimate."
        )


        st.info(
            "🚑 Ambulance navigation remains "
            "on the intended route."
        )


    # ========================================================
    # COMPROMISED RESULT
    # ========================================================

    elif prediction.upper() == "COMPROMISED":

        st.error(
            "🔴 COMPROMISED — "
            "Malicious CI/CD activity detected!"
        )


        st.warning(
            "⚠️ The red route represents a "
            "simulated malicious redirection."
        )


        st.error(
            "🚨 SECURITY ALERT — "
            "The deployed navigation software "
            "may have been tampered with."
        )


    # ========================================================
    # UNKNOWN RESULT
    # ========================================================

    else:

        st.warning(

            f"⚠️ ML Prediction: {prediction}"
        )


# ============================================================
# ROUTE CALCULATION
# ============================================================

@st.cache_data(show_spinner=False)
def calculate_routes(destination_name):


    # ========================================================
    # AMBULANCE START LOCATION
    # ========================================================

    ambulance_lat = 26.7164127

    ambulance_lon = 88.4309916


    # ========================================================
    # GEOCODE DESTINATION
    # ========================================================

    destination_lat, destination_lon = ox.geocode(
        destination_name
    )


    # ========================================================
    # VALIDATE DESTINATION
    # ========================================================

    if not (

        26.50 <= destination_lat <= 27.00

        and

        88.15 <= destination_lon <= 88.60

    ):

        raise ValueError(

            "Destination must be within the "
            "Siliguri region."
        )


    # ========================================================
    # ROAD NETWORK BOUNDING BOX
    # ========================================================

    north = max(

        ambulance_lat,

        destination_lat

    ) + 0.04


    south = min(

        ambulance_lat,

        destination_lat

    ) - 0.04


    east = max(

        ambulance_lon,

        destination_lon

    ) + 0.04


    west = min(

        ambulance_lon,

        destination_lon

    ) - 0.04


    # ========================================================
    # DOWNLOAD ROAD NETWORK
    # ========================================================

    G = ox.graph_from_bbox(

        (

            west,

            south,

            east,

            north

        ),

        network_type="drive"
    )


    # ========================================================
    # CREATE SIMPLE DIRECTED GRAPH
    # ========================================================

    G_simple = nx.DiGraph()


    for u, v, data in G.edges(data=True):

        length = data.get(
            "length",
            1
        )


        if (

            G_simple.has_edge(u, v)

            and

            G_simple[u][v]["length"] <= length

        ):

            continue


        G_simple.add_edge(

            u,

            v,

            length=length
        )


    # ========================================================
    # FIND START NODE
    # ========================================================

    start_node = ox.distance.nearest_nodes(

        G,

        ambulance_lon,

        ambulance_lat
    )


    # ========================================================
    # FIND DESTINATION NODE
    # ========================================================

    destination_node = ox.distance.nearest_nodes(

        G,

        destination_lon,

        destination_lat
    )


    # ========================================================
    # LEGITIMATE ROUTE
    # ========================================================

    original_route = nx.shortest_path(

        G_simple,

        start_node,

        destination_node,

        weight="length"
    )


    # ========================================================
    # MALICIOUS DESTINATION CANDIDATES
    # ========================================================

    malicious_candidates = [

        (
            destination_lat + 0.055,
            destination_lon + 0.045
        ),

        (
            destination_lat - 0.055,
            destination_lon + 0.045
        ),

        (
            destination_lat + 0.045,
            destination_lon - 0.055
        ),

        (
            destination_lat - 0.045,
            destination_lon - 0.055
        )
    ]


    malicious_node = None

    malicious_lat = None

    malicious_lon = None


    # ========================================================
    # FIND DIFFERENT UNAUTHORIZED NODE
    # ========================================================

    for lat, lon in malicious_candidates:

        if not (

            26.50 <= lat <= 27.00

            and

            88.15 <= lon <= 88.60

        ):

            continue


        try:

            node = ox.distance.nearest_nodes(

                G,

                lon,

                lat
            )


            node_lat = G.nodes[node]["y"]

            node_lon = G.nodes[node]["x"]


            if (

                abs(node_lat - destination_lat) > 0.025

                or

                abs(node_lon - destination_lon) > 0.025

            ):

                malicious_node = node

                malicious_lat = node_lat

                malicious_lon = node_lon

                break


        except Exception:

            continue


    # ========================================================
    # FALLBACK MALICIOUS DESTINATION
    # ========================================================

    if malicious_node is None:

        malicious_lat = 26.780

        malicious_lon = 88.400


        malicious_node = ox.distance.nearest_nodes(

            G,

            malicious_lon,

            malicious_lat
        )


        malicious_lat = G.nodes[
            malicious_node
        ]["y"]


        malicious_lon = G.nodes[
            malicious_node
        ]["x"]


    # ========================================================
    # COMPROMISED ROUTE
    # ========================================================

    compromised_route = nx.shortest_path(

        G_simple,

        start_node,

        malicious_node,

        weight="length"
    )


    # ========================================================
    # CONVERT LEGITIMATE ROUTE
    # ========================================================

    original_coords = [

        (

            G.nodes[node]["y"],

            G.nodes[node]["x"]

        )

        for node in original_route
    ]


    # ========================================================
    # CONVERT COMPROMISED ROUTE
    # ========================================================

    compromised_coords = [

        (

            G.nodes[node]["y"],

            G.nodes[node]["x"]

        )

        for node in compromised_route
    ]


    # ========================================================
    # LEGITIMATE DISTANCE
    # ========================================================

    original_distance = sum(

        G_simple[
            original_route[i]
        ][
            original_route[i + 1]
        ]["length"]

        for i in range(

            len(original_route) - 1

        )
    )


    # ========================================================
    # COMPROMISED DISTANCE
    # ========================================================

    compromised_distance = sum(

        G_simple[
            compromised_route[i]
        ][
            compromised_route[i + 1]
        ]["length"]

        for i in range(

            len(compromised_route) - 1

        )
    )


    return {

        "original_coords":
            original_coords,

        "compromised_coords":
            compromised_coords,

        "original_distance":
            original_distance,

        "compromised_distance":
            compromised_distance,

        "destination_lat":
            destination_lat,

        "destination_lon":
            destination_lon,

        "malicious_lat":
            malicious_lat,

        "malicious_lon":
            malicious_lon
    }


# ============================================================
# GENERATE ROUTE BUTTON
# ============================================================

if st.session_state.prediction:

    st.markdown(
        '<div class="section-title">'
        '🗺️ Ambulance Route'
        '</div>',
        unsafe_allow_html=True
    )


    if st.button(

        "🧭 Generate Ambulance Route",

        use_container_width=True

    ):


        if not st.session_state.destination_name:

            st.error(
                "❌ Please enter a destination."
            )

            st.stop()


        try:

            with st.spinner(
                "🌐 Calculating ambulance route..."
            ):

                route_data = calculate_routes(

                    st.session_state.destination_name
                )


            # =================================================
            # STORE ROUTE DATA
            # =================================================

            st.session_state.original_route_coords = (
                route_data["original_coords"]
            )


            st.session_state.compromised_route_coords = (
                route_data["compromised_coords"]
            )


            st.session_state.original_route_distance = (
                route_data["original_distance"]
            )


            st.session_state.compromised_route_distance = (
                route_data["compromised_distance"]
            )


            st.session_state.destination_lat = (
                route_data["destination_lat"]
            )


            st.session_state.destination_lon = (
                route_data["destination_lon"]
            )


            st.session_state.malicious_lat = (
                route_data["malicious_lat"]
            )


            st.session_state.malicious_lon = (
                route_data["malicious_lon"]
            )


            st.session_state.route_ready = True


            st.rerun()


        except Exception as e:

            st.error(
                "❌ Unable to calculate the route."
            )

            st.exception(e)


# ============================================================
# MAP DISPLAY
# ============================================================

if (

    st.session_state.route_ready

    and

    st.session_state.original_route_coords

):


    original_coords = (
        st.session_state.original_route_coords
    )


    # ========================================================
    # MAP CENTER
    # ========================================================

    center_lat = (

        original_coords[0][0]

        +

        st.session_state.destination_lat

    ) / 2


    center_lon = (

        original_coords[0][1]

        +

        st.session_state.destination_lon

    ) / 2


    # ========================================================
    # CREATE MAP
    # ========================================================

    m = folium.Map(

        location=[

            center_lat,

            center_lon

        ],

        zoom_start=12,

        tiles="OpenStreetMap"
    )


    # ========================================================
    # AMBULANCE MARKER
    # ========================================================

    folium.Marker(

        location=original_coords[0],

        popup="🚑 Ambulance Starting Point",

        tooltip="🚑 Ambulance",

        icon=folium.Icon(

            color="blue",

            icon="ambulance",

            prefix="fa"
        )

    ).add_to(m)


    # ========================================================
    # LEGITIMATE DESTINATION
    # ========================================================

    folium.Marker(

        location=[

            st.session_state.destination_lat,

            st.session_state.destination_lon

        ],

        popup=(

            "🟢 Intended Destination<br>"

            +

            st.session_state.destination_name

        ),

        tooltip="🟢 Intended Destination",

        icon=folium.Icon(

            color="green",

            icon="hospital-o",

            prefix="fa"
        )

    ).add_to(m)


    # ========================================================
    # GREEN LEGITIMATE ROUTE
    # ========================================================

    folium.PolyLine(

        locations=original_coords,

        color="green",

        weight=7,

        opacity=0.85,

        tooltip="🟢 Legitimate Ambulance Route"

    ).add_to(m)


    # ========================================================
    # RED COMPROMISED ROUTE
    # ONLY IF MODEL PREDICTS COMPROMISED
    # ========================================================

    if st.session_state.prediction.upper() == "COMPROMISED":

        compromised_coords = (
            st.session_state.compromised_route_coords
        )


        # ====================================================
        # UNAUTHORIZED DESTINATION
        # ====================================================

        folium.Marker(

            location=[

                st.session_state.malicious_lat,

                st.session_state.malicious_lon

            ],

            popup=(

                "🔴 Unauthorized Destination<br>"

                "Simulated malicious redirection"

            ),

            tooltip="🔴 Unauthorized Destination",

            icon=folium.Icon(

                color="red",

                icon="warning-sign"
            )

        ).add_to(m)


        # ====================================================
        # RED ROUTE
        # ====================================================

        folium.PolyLine(

            locations=compromised_coords,

            color="red",

            weight=7,

            opacity=0.85,

            tooltip="🔴 Simulated Compromised Route"

        ).add_to(m)


    # ========================================================
    # MAP LEGEND
    # ========================================================

    legend_html = """

    <div style="
        position: fixed;
        bottom: 30px;
        left: 30px;
        width: 260px;
        z-index: 9999;
        background-color: white;
        border: 2px solid grey;
        border-radius: 8px;
        padding: 12px;
        font-size: 14px;
    ">

    <b>🚑 Route Legend</b>

    <br><br>

    <span style="color:green;">
        ━━━━━
    </span>
    Legitimate Route

    <br>

    <span style="color:blue;">
        ●
    </span>
    Ambulance

    <br>

    <span style="color:green;">
        ●
    </span>
    Intended Destination

    """


    if st.session_state.prediction.upper() == "COMPROMISED":

        legend_html += """

        <br>

        <span style="color:red;">
            ━━━━━
        </span>
        Compromised Route

        <br>

        <span style="color:red;">
            ●
        </span>
        Unauthorized Destination

        """


    legend_html += "</div>"


    m.get_root().html.add_child(

        folium.Element(
            legend_html
        )
    )


    # ========================================================
    # FIT MAP TO ROUTES
    # ========================================================

    all_coords = list(
        original_coords
    )


    if (

        st.session_state.prediction.upper()
        == "COMPROMISED"

    ):

        all_coords.extend(

            st.session_state.compromised_route_coords

        )


    m.fit_bounds(
        all_coords
    )


    # ========================================================
    # DISPLAY MAP
    # ========================================================

    st_folium(

        m,

        width=None,

        height=650,

        key="ambulance_route_map"
    )


    # ========================================================
    # ROUTE ANALYSIS
    # ========================================================

    st.markdown(
        '<div class="section-title">'
        '📏 Route Analysis'
        '</div>',
        unsafe_allow_html=True
    )


    legitimate_km = (

        st.session_state.original_route_distance

        / 1000
    )


    # ========================================================
    # NORMAL ROUTE METRICS
    # ========================================================

    if st.session_state.prediction.upper() == "NORMAL":

        col1, col2, col3 = st.columns(3)


        with col1:

            st.metric(

                "🟢 Legitimate Route",

                f"{legitimate_km:.2f} km"
            )


        with col2:

            st.metric(

                "Route Status",

                "SECURE"
            )


        with col3:

            st.metric(

                "Destination",

                st.session_state.destination_name
            )


    # ========================================================
    # COMPROMISED ROUTE METRICS
    # ========================================================

    elif st.session_state.prediction.upper() == "COMPROMISED":

        malicious_km = (

            st.session_state.compromised_route_distance

            / 1000
        )


        difference = (

            malicious_km

            -

            legitimate_km
        )


        col1, col2, col3 = st.columns(3)


        with col1:

            st.metric(

                "🟢 Legitimate Route",

                f"{legitimate_km:.2f} km"
            )


        with col2:

            st.metric(

                "🔴 Compromised Route",

                f"{malicious_km:.2f} km"
            )


        with col3:

            st.metric(

                "Route Difference",

                f"{difference:+.2f} km"
            )


        st.error(

            "🚨 Route integrity compromised — "
            "the red path represents the simulated "
            "malicious redirection."
        )


# ============================================================
# SYSTEM FLOW
# ============================================================

st.markdown(
    '<div class="section-title">'
    '⚙️ System Flow'
    '</div>',
    unsafe_allow_html=True
)


st.info(

    "CI/CD Telemetry → ML Threat Detection → "
    "Security Classification → Route Validation → "
    "Malicious Redirection Simulation"
)


# ============================================================
# FOOTER
# ============================================================

st.markdown(

    '<div class="footer">'
    '6X Innovate Hackathon | '
    'Autonomous Ambulance Security'
    '</div>',

    unsafe_allow_html=True
)