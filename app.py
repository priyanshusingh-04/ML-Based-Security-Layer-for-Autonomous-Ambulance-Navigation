import streamlit as st
import pickle
import numpy as np
import pandas as pd
import networkx as nx
import osmnx as ox
import folium

from streamlit_folium import st_folium




st.set_page_config(
    page_title="Autonomous Ambulance Security",
    page_icon="🚑",
    layout="wide",
    initial_sidebar_state="expanded"
)


st.markdown(
    """
    <style>

    .stApp {
        background-color: #0b1120;
    }

    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 2rem;
    }

    .main-title {
        text-align: center;
        font-size: 42px;
        font-weight: 800;
        margin-bottom: 5px;
    }

    .subtitle {
        text-align: center;
        font-size: 18px;
        margin-bottom: 25px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


@st.cache_resource
def load_model():

    with open("model.pkl", "rb") as f:
        model = pickle.load(f)

    with open("scaler.pkl", "rb") as f:
        scaler = pickle.load(f)

    return model, scaler


try:

    model, scaler = load_model()

    model_loaded = True

except Exception as e:

    model_loaded = False

    st.error(
        "❌ Unable to load model.pkl or scaler.pkl"
    )

    st.exception(e)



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



FEATURE_DESCRIPTIONS = {

    "build_duration_sec":
        "CI/CD build execution time in seconds.",

    "commit_frequency_per_day":
        "Number of commits per day.",

    "code_changes":
        "Number of code changes.",

    "failed_builds_24h":
        "Failed builds in the last 24 hours.",

    "deployment_frequency_24h":
        "Deployments during the last 24 hours.",

    "files_modified":
        "Number of modified files.",

    "dependency_changes":
        "Number of dependency changes.",

    "authentication_failures":
        "Failed authentication attempts.",

    "privilege_changes":
        "Privilege changes detected.",

    "unknown_ip":
        "Activity from an unknown IP.",

    "after_hours_commit":
        "Commit made outside normal working hours.",

    "pipeline_config_changes":
        "Changes to CI/CD pipeline configuration.",

    "artifact_modification":
        "Build artifact modification detected.",

    "unsigned_artifact":
        "Artifact is unsigned.",

    "suspicious_dependency":
        "Suspicious dependency detected.",

    "network_connections":
        "Number of network connections.",

    "data_transfer_mb":
        "Data transferred in MB.",

    "deployment_target_changes":
        "Deployment target was changed.",

    "security_scan_failures":
        "Failed security scans.",

    "rollback_count_24h":
        "Rollbacks during the last 24 hours."
}




BINARY_FEATURES = [
    "unknown_ip",
    "after_hours_commit",
    "pipeline_config_changes",
    "artifact_modification",
    "unsigned_artifact",
    "suspicious_dependency",
    "deployment_target_changes"
]



if model_loaded:

    if hasattr(model, "n_features_in_"):

        if model.n_features_in_ != len(FEATURES):

            st.error(
                f"Model expects {model.n_features_in_} "
                f"features but {len(FEATURES)} were provided."
            )

            st.stop()



defaults = {

    "prediction": None,

    "confidence": None,

    "compromised": None,

    "probabilities": None,

    "risk_score": None,

    "route_ready": False,

    "original_route_coords": None,

    "compromised_route_coords": None,

    "original_route_distance": None,

    "compromised_route_distance": None,

    "destination_name": None,

    "destination_lat": None,

    "destination_lon": None,

    "malicious_lat": None,

    "malicious_lon": None
}


for key, value in defaults.items():

    if key not in st.session_state:

        st.session_state[key] = value



st.markdown(
    '<div class="main-title">'
    '🚑 AUTONOMOUS AMBULANCE SECURITY'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'AI-Powered CI/CD Threat Detection & Secure Navigation'
    '</div>',
    unsafe_allow_html=True
)

st.divider()



c1, c2, c3, c4 = st.columns(4)


with c1:

    st.metric(
        "SYSTEM",
        "ONLINE"
    )


with c2:

    st.metric(
        "ML MODEL",
        "RANDOM FOREST"
    )


with c3:

    st.metric(
        "FEATURES",
        "20"
    )


with c4:

    st.metric(
        "SECURITY",
        "ACTIVE"
    )


st.divider()



with st.sidebar:

    st.header(
        "🚑 Ambulance Control"
    )

    st.write(
        "AI-powered security monitoring for "
        "autonomous ambulance software."
    )

    st.divider()

    st.subheader(
        "CI/CD Pipeline"
    )

    st.write(" Code Commit")

    st.write(" Build")

    st.write(" Testing")

    st.write(" Security Analysis")

    st.write(" Security Gate")

    st.write("Deployment")

    st.divider()

    st.subheader(
        "Navigation"
    )

    st.write(
        "📍 Source: Siliguri"
    )

    st.write(
        "🎯 User-defined Destination"
    )

    st.divider()

    st.caption(
        "6X Innovate Hackathon"
    )


st.header(
    "🎯 Ambulance Destination"
)

st.write(
    "Enter the destination where the ambulance "
    "is supposed to travel."
)


destination_input = st.text_input(
    "Destination",
    placeholder=(
        "Example: North Bengal Medical College, Siliguri"
    ),
    help=(
        "Enter a hospital, medical college, "
        "clinic or any valid destination."
    )
)



st.header(
    "🔐 CI/CD Security Analysis"
)

st.write(
    "Enter the telemetry values collected "
    "from the CI/CD pipeline."
)



inputs = []


if model_loaded:

    columns = st.columns(2)


    for i, feature in enumerate(FEATURES):

        with columns[i % 2]:

            if feature in BINARY_FEATURES:

                value = st.selectbox(

                    feature,

                    options=[0, 1],

                    format_func=lambda x:
                        "No / Normal"
                        if x == 0
                        else "Yes / Detected",

                    help=FEATURE_DESCRIPTIONS[feature],

                    key=f"feature_{i}"

                )

            else:

                value = st.number_input(

                    feature,

                    min_value=0.0,

                    value=0.0,

                    step=0.1,

                    help=FEATURE_DESCRIPTIONS[feature],

                    key=f"feature_{i}"

                )


            inputs.append(value)




st.divider()


analyze_button = st.button(
    " ANALYZE DEPLOYMENT",
    use_container_width=True,
    type="primary"
)




if analyze_button:

    try:



        features_df = pd.DataFrame(
            [inputs],
            columns=FEATURES
        )



        scaled_features = scaler.transform(
            features_df
        )



        prediction = model.predict(
            scaled_features
        )[0]


  
        if hasattr(
            model,
            "predict_proba"
        ):

            probabilities = model.predict_proba(
                scaled_features
            )[0]

        else:

            probabilities = None



        prediction_label = str(
            prediction
        ).upper()


 

        compromised_probability = 0.0


        if (
            probabilities is not None
            and hasattr(model, "classes_")
        ):

            classes = [
                str(c).upper()
                for c in model.classes_
            ]


            if "COMPROMISED" in classes:

                compromised_index = (
                    classes.index(
                        "COMPROMISED"
                    )
                )


                compromised_probability = (

                    probabilities[
                        compromised_index
                    ]

                    * 100

                )




        if probabilities is not None:

            confidence = (
                np.max(probabilities)
                * 100
            )

        else:

            confidence = 100.0


        # ----------------------------------------------------
        # SECURITY STATUS
        # ----------------------------------------------------

        compromised = (
            prediction_label
            == "COMPROMISED"
        )




        st.session_state.prediction = (
            prediction_label
        )

        st.session_state.confidence = (
            confidence
        )

        st.session_state.compromised = (
            compromised
        )

        st.session_state.probabilities = (
            probabilities
        )

        st.session_state.risk_score = (
            compromised_probability
        )


    except Exception as e:

        st.error(
            "Prediction failed."
        )

        st.exception(e)



if st.session_state.prediction is not None:

    st.divider()

    st.header(
        "🛡️ Current Security Status"
    )


    if st.session_state.compromised:

        st.error(
            " COMPROMISED"
        )

        st.warning(
            " Potential malicious activity detected "
            "in the CI/CD pipeline."
        )

        st.error(
            "DEPLOYMENT BLOCKED"
        )

        st.write(
            "The navigation software may have been "
            "tampered with and must not be trusted."
        )


    else:

        st.success(
            " NORMAL"
        )

        st.info(
            "No significant compromise detected "
            "in the CI/CD pipeline."
        )

        st.success(
            " DEPLOYMENT APPROVED"
        )

        st.write(
            "The navigation software can proceed "
            "to the ambulance."
        )




    m1, m2 = st.columns(2)


    with m1:

        st.metric(
            "MODEL CONFIDENCE",
            f"{st.session_state.confidence:.2f}%"
        )


    with m2:

        st.metric(
            "COMPROMISE RISK",
            f"{st.session_state.risk_score:.2f}%"
        )




    st.subheader(
        "📊 Model Confidence"
    )


    confidence_value = int(
        max(
            0,
            min(
                st.session_state.confidence,
                100
            )
        )
    )


    st.progress(
        confidence_value
    )




if st.session_state.prediction is not None:

    with st.expander(
        "🔧 Technical Model Information"
    ):

        st.write(
            "Prediction:",
            st.session_state.prediction
        )

        st.write(
            "Model Confidence:",
            f"{st.session_state.confidence:.2f}%"
        )

        st.write(
            "Compromise Risk:",
            f"{st.session_state.risk_score:.2f}%"
        )


        if hasattr(
            model,
            "classes_"
        ):

            st.write(
                "Model Classes:",
                list(model.classes_)
            )



@st.cache_data(
    show_spinner=False
)
def calculate_routes(
    destination_name
):


    G = ox.graph_from_place(
        "Siliguri, India",
        network_type="drive"
    )



    G_simple = nx.DiGraph()


    G_simple.add_nodes_from(
        G.nodes(
            data=True
        )
    )


    for u, v, data in G.edges(
        data=True
    ):

        length = data.get(
            "length",
            float("inf")
        )


        if not G_simple.has_edge(
            u,
            v
        ):

            G_simple.add_edge(
                u,
                v,
                length=length,
                weight=length
            )


        elif (
            length
            <
            G_simple[u][v]["weight"]
        ):

            G_simple[u][v]["weight"] = (
                length
            )

            G_simple[u][v]["length"] = (
                length
            )


    source = ox.nearest_nodes(

        G,

        X=88.4309916,

        Y=26.7164127

    )


    destination_point = ox.geocode(
        destination_name
    )


    destination_lat = (
        destination_point[0]
    )

    destination_lon = (
        destination_point[1]
    )


    if not (
        26.50
        <= destination_lat
        <= 27.00
        and
        88.15
        <= destination_lon
        <= 88.60
    ):

        raise ValueError(
            "Destination must be within the "
            "Siliguri demonstration area."
        )


    original_target = ox.nearest_nodes(

        G,

        X=destination_lon,

        Y=destination_lat

    )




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


    malicious_target = None

    malicious_lat = None

    malicious_lon = None



    for lat, lon in malicious_candidates:

        try:

            node = ox.nearest_nodes(
                G,
                X=lon,
                Y=lat
            )


            node_lat = (
                G.nodes[node]["y"]
            )

            node_lon = (
                G.nodes[node]["x"]
            )


            distance_lat = abs(
                node_lat
                -
                destination_lat
            )

            distance_lon = abs(
                node_lon
                -
                destination_lon
            )


            # Require meaningful separation

            if (
                distance_lat > 0.025
                or
                distance_lon > 0.025
            ):

                malicious_target = node

                malicious_lat = node_lat

                malicious_lon = node_lon

                break

        except Exception:

            continue


    if malicious_target is None:

        malicious_target = ox.nearest_nodes(

            G,

            X=88.400000,

            Y=26.780000

        )


        malicious_lat = (
            G.nodes[
                malicious_target
            ]["y"]
        )

        malicious_lon = (
            G.nodes[
                malicious_target
            ]["x"]
        )



    original_route = nx.shortest_path(

        G_simple,

        source,

        original_target,

        weight="weight"

    )




    compromised_route = nx.shortest_path(

        G_simple,

        source,

        malicious_target,

        weight="weight"

    )



    original_coords = [

        (
            G_simple.nodes[node]["y"],
            G_simple.nodes[node]["x"]
        )

        for node in original_route

    ]


    compromised_coords = [

        (
            G_simple.nodes[node]["y"],
            G_simple.nodes[node]["x"]
        )

        for node in compromised_route

    ]


    original_distance = sum(

        G_simple[u][v]["length"]

        for u, v in zip(

            original_route[:-1],

            original_route[1:]

        )

    )


    compromised_distance = sum(

        G_simple[u][v]["length"]

        for u, v in zip(

            compromised_route[:-1],

            compromised_route[1:]

        )

    )


    return (

        original_coords,

        compromised_coords,

        original_distance / 1000,

        compromised_distance / 1000,

        destination_lat,

        destination_lon,

        malicious_lat,

        malicious_lon

    )



if destination_input:

    st.caption(
        f"Selected destination: **{destination_input}**"
    )



st.divider()

st.header(
    " Emergency Ambulance Navigation"
)

st.write(
    "The green route represents the intended destination. "
    "If the CI/CD pipeline is compromised, the red route "
    "shows a simulated unauthorized redirection."
)


route_button = st.button(
    " CALCULATE EMERGENCY ROUTE",
    use_container_width=True
)




if route_button:

    if not destination_input.strip():

        st.error(
            "Please enter an ambulance destination first."
        )

    else:

        try:

            with st.spinner(
                "Finding destination and calculating routes..."
            ):

                (
                    original_coords,
                    compromised_coords,
                    original_distance,
                    compromised_distance,
                    destination_lat,
                    destination_lon,
                    malicious_lat,
                    malicious_lon

                ) = calculate_routes(
                    destination_input.strip()
                )


            st.session_state.original_route_coords = (
                original_coords
            )

            st.session_state.compromised_route_coords = (
                compromised_coords
            )

            st.session_state.original_route_distance = (
                original_distance
            )

            st.session_state.compromised_route_distance = (
                compromised_distance
            )

            st.session_state.destination_name = (
                destination_input
            )

            st.session_state.destination_lat = (
                destination_lat
            )

            st.session_state.destination_lon = (
                destination_lon
            )

            st.session_state.malicious_lat = (
                malicious_lat
            )

            st.session_state.malicious_lon = (
                malicious_lon
            )

            st.session_state.route_ready = True


            st.success(
                "✅ Routes calculated successfully."
            )


        except Exception as e:

            st.error(
                "❌ Unable to find the destination."
            )

            st.info(
                "Try entering a complete destination, "
                "for example: "
                "North Bengal Medical College, Siliguri"
            )

            st.exception(e)



if (
    st.session_state.route_ready
    and
    st.session_state.original_route_coords
    is not None
):

    original_coords = (
        st.session_state.original_route_coords
    )

    compromised_coords = (
        st.session_state.compromised_route_coords
    )


    m = folium.Map(

        location=original_coords[0],

        zoom_start=12,

        control_scale=True

    )


    folium.Marker(

        location=original_coords[0],

        popup="🚑 Ambulance Current Location",

        tooltip="🚑 Ambulance",

        icon=folium.Icon(

            color="blue",

            icon="plus"

        )

    ).add_to(m)


    folium.Marker(

        location=original_coords[-1],

        popup=(
            "🏥 LEGITIMATE DESTINATION<br>"
            +
            str(
                st.session_state.destination_name
            )
        ),

        tooltip=(
            "🟢 User's Destination"
        ),

        icon=folium.Icon(

            color="green",

            icon="plus"

        )

    ).add_to(m)



    folium.PolyLine(

        locations=original_coords,

        color="green",

        weight=7,

        opacity=0.9,

        tooltip=(
            "🟢 LEGITIMATE ROUTE"
        )

    ).add_to(m)



    if st.session_state.compromised:


        folium.Marker(

            location=compromised_coords[-1],

            popup=(
                "⚠️ UNAUTHORIZED DESTINATION<br>"
                "Simulated malicious redirection"
            ),

            tooltip=(
                "🔴 Unauthorized Destination"
            ),

            icon=folium.Icon(

                color="red",

                icon="warning-sign"

            )

        ).add_to(m)


        folium.PolyLine(

            locations=compromised_coords,

            color="red",

            weight=7,

            opacity=0.9,

            tooltip=(
                "🔴 COMPROMISED / REDIRECTED ROUTE"
            )

        ).add_to(m)


        st.error(
            "🚨 COMPROMISED NAVIGATION DETECTED"
        )

        st.warning(
            "The red route represents a simulated "
            "unauthorized navigation path."
        )


        r1, r2, r3 = st.columns(3)


        with r1:

            st.metric(

                "LEGITIMATE ROUTE",

                f"{st.session_state.original_route_distance:.2f} km"

            )


        with r2:

            st.metric(

                "COMPROMISED ROUTE",

                f"{st.session_state.compromised_route_distance:.2f} km"

            )


        with r3:

            st.metric(

                "NAVIGATION STATUS",

                "REDIRECTED"

            )


    else:

        st.success(
            "🟢 Secure navigation route active."
        )


        r1, r2, r3 = st.columns(3)


        with r1:

            st.metric(

                "ROUTE DISTANCE",

                f"{st.session_state.original_route_distance:.2f} km"

            )


        with r2:

            st.metric(

                "SOURCE",

                "Siliguri"

            )


        with r3:

            st.metric(

                "DESTINATION",

                st.session_state.destination_name

            )


    all_coordinates = list(
        original_coords
    )


    if st.session_state.compromised:

        all_coordinates.extend(
            compromised_coords
        )


    if all_coordinates:

        lats = [
            p[0]
            for p in all_coordinates
        ]

        lons = [
            p[1]
            for p in all_coordinates
        ]


        m.fit_bounds(

            [

                [
                    min(lats),
                    min(lons)
                ],

                [
                    max(lats),
                    max(lons)
                ]

            ]

        )



    legend_html = """

    <div style="
        position: fixed;
        bottom: 30px;
        left: 30px;
        width: 245px;
        background-color: white;
        border: 2px solid grey;
        z-index: 9999;
        font-size: 14px;
        padding: 12px;
        border-radius: 8px;
    ">

        <b>🚑 Navigation Security</b>

        <br><br>

        <span style="color:green;">
        ━━━━━━━━━
        </span>

        🟢 Legitimate Route

        <br><br>

        <span style="color:red;">
        ━━━━━━━━━
        </span>

        🔴 Compromised Route

        <br><br>

        🏥 User Destination

        <br>

        ⚠️ Unauthorized Destination

    </div>

    """


    m.get_root().html.add_child(

        folium.Element(
            legend_html
        )

    )



    st_folium(

        m,

        width="100%",

        height=650,

        key="ambulance_route_map"

    )



st.divider()

st.header(
    "🔄 Security & Navigation Flow"
)


f1, f2, f3, f4, f5 = st.columns(5)


with f1:

    st.info(
        "👨‍💻\n\n"
        "**CODE COMMIT**"
    )


with f2:

    st.info(
        "⚙️\n\n"
        "**CI/CD BUILD**"
    )


with f3:

    st.info(
        "🤖\n\n"
        "**THREAT DETECTION**"
    )


with f4:

    st.info(
        "🛡️\n\n"
        "**SECURITY GATE**"
    )


with f5:

    st.info(
        "🚑\n\n"
        "**AMBULANCE**"
    )


st.divider()

st.caption(
    "6X Innovate Hackathon • "
    "AI-Based CI/CD Threat Detection • "
    "Autonomous Ambulance Protection"
)