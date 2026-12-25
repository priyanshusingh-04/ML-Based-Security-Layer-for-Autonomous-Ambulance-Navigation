import pickle

# Load the trained model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

# Load the scaler
with open("scaler.pkl", "rb") as f:
    scaler = pickle.load(f)

print("=" * 60)
print("MODEL INFORMATION")
print("=" * 60)

print("Model type:")
print(type(model))

print("\nNumber of features:")
if hasattr(model, "n_features_in_"):
    print(model.n_features_in_)
else:
    print("Not available")

print("\nFeature names:")
if hasattr(model, "feature_names_in_"):
    print(model.feature_names_in_)
else:
    print("Feature names not stored in model")

print("\nClasses:")
if hasattr(model, "classes_"):
    print(model.classes_)
else:
    print("Classes not available")

print("\n" + "=" * 60)
print("SCALER INFORMATION")
print("=" * 60)

print("Scaler type:")
print(type(scaler))

print("\nNumber of scaler features:")
if hasattr(scaler, "n_features_in_"):
    print(scaler.n_features_in_)
else:
    print("Not available")

print("\nScaler mean:")
if hasattr(scaler, "mean_"):
    print(scaler.mean_)
else:
    print("Not available")