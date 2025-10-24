import os


# Base directory (project root)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Data directories
DATA_DIR = os.path.join(BASE_DIR, 'data')

# Data files
RAW_DATA_PATH = os.path.join(DATA_DIR, 'Diamonds.csv')

# Numeric features
NUMERIC_FEATURES = ['carat', 'depth', 'table', 'x', 'y', 'z']

# Categorical features
CATEGORICAL_FEATURES = ['cut', 'color', 'clarity']

# Target variable
TARGET = ['price']

# Cut quality encoding (ordinal: Fair < Good < Very Good < Premium < Ideal)
CUT_ENCODING = {
    'Fair': 1,
    'Good': 2,
    'Very Good': 3,
    'Premium': 4,
    'Ideal': 5
}

# Color encoding (ordinal: J < I < H < G < F < E < D)
COLOR_ENCODING = {
    'J': 1,
    'I': 2,
    'H': 3,
    'G': 4,
    'F': 5,
    'E': 6,
    'D': 7
}

# Clarity encoding (ordinal: I1 < SI2 < SI1 < VS2 < VS1 < VVS2 < VVS1 < IF)
CLARITY_ENCODING = {
    'I1': 1,
    'SI2': 2,
    'SI1': 3,
    'VS2': 4,
    'VS1': 5,
    'VVS2': 6,
    'VVS1': 7,
    'IF': 8
}

# Train-test split
TEST_SIZE = 0.2
RANDOM_STATE = 42

# Numeric preprocessing
KNN_N_NEIGHBORS = 5
KNN_WEIGHTS = 'distance'
IFOREST_CONTAMINATION = 0.01

# Artifact directories
ARTIFCAT_DIR = os.path.join(BASE_DIR,'artifact')

# Artifact files
PREPROCESSING_ARTIFACT_PATH = os.path.join(ARTIFCAT_DIR, 'preprocessing.pkl')

# Model directory
MODEL_DIR = os.path.join(ARTIFCAT_DIR, 'models')

MODEL_VERSION = "rf_v1.pkl"

BEST_MODEL = "rf_v1.pkl"

# Model files
BEST_MODEL_PATH = os.path.join(MODEL_DIR, BEST_MODEL)