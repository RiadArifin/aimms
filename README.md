# Aimms — Artificial Intelligence Model Making System

Aimms is a desktop app for building machine learning models without writing code. It is meant for people new to machine learning and for small businesses that want to use AI. You load one or more CSV files, pick an algorithm, choose how to preprocess the data and which features to keep, then train the model and save it to disk.

The interface is built with [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter). The models come from scikit-learn and Keras.

## Features

- **Load several CSV files at once.** Files that share the same columns are joined into one dataset.
- **Data preview.** Every row and column appears in a scrollable table.
- **Three algorithms:**
  - Random Forest (scikit-learn)
  - Dense Deep Learning (a Keras feed-forward network)
  - RNN LSTM (a Keras LSTM network)
- **Preprocessing options:** label encoding, drop NaN rows, shuffle, standardize, and min-max scale. Each algorithm turns on a sensible default set, and you can change it.
- **Automatic feature selection.** `SelectKBest` with the chi-squared test scores every column and keeps the top *k* (by default, about half of the columns).
- **Adjustable training settings:** epochs and batch size for the neural networks, `n_estimators` for Random Forest.
- **Model export.** The trained model is saved as a `.sav` file, along with `Target_Values.csv`, which maps the original target labels to the numbers the model predicts.

## Project structure

```
.
├── main.py                    # Entry point: builds the window, the pages and the navigation
├── change_page.py             # Moves between pages with Previous/Next
├── browse_file.py             # Opens the CSV files, fills the data view and the algorithm picker
├── pre_processing_options.py  # Preprocessing checkboxes and feature-selection page controls
├── pre_process.py             # Label encoding, standardization and scaling helpers
├── feature_selection.py       # Applies preprocessing, runs SelectKBest, builds the train page
├── model_maker.py             # Builds, trains, evaluates and saves the model
├── LICENSE                    # MIT License
└── docs/
    └── Aimms_User_Manual.pdf  # Step-by-step user manual with screenshots
```

## Requirements

- Python 3.9 or later
- Tkinter (included with most Python installers. On Debian or Ubuntu, run `sudo apt install python3-tk`)

Python packages:

```
pandas
numpy
scikit-learn
customtkinter
tensorflow     # provides keras
joblib
```

## Installation

```bash
git clone https://github.com/<your-username>/aimms.git
cd aimms

python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

pip install pandas numpy scikit-learn customtkinter tensorflow joblib
```

To install the same versions every time, save them to a requirements file with `pip freeze > requirements.txt`. Others can then run `pip install -r requirements.txt`.

## Usage

```bash
python main.py
```

1. **Home.** Click **Browse** and select one or more CSV files. The **Next** button turns on after you choose a file.
2. **Data.** Look over the loaded data. If you chose several files, they appear joined into one table.
3. **Preprocess.** Choose an algorithm. The default preprocessing options for that algorithm are ticked, and you can change them.
4. **Features.** Choose the target column and, if you like, the number of features to keep. Then click **Select**. The left side shows each column's score, and the right side shows the columns that were kept.
5. **Train.** Change epochs and batch size (or `n_estimators`) if needed, then click **Train**. When training ends, pick a folder. The model and `Target_Values.csv` are saved there, and the accuracy and runtime appear on screen.

For screenshots of each step, see the [user manual](docs/Aimms_User_Manual.pdf).

### Default preprocessing per algorithm

| Algorithm           | Encode | Drop NaN | Shuffle | Standardize | Scale |
|---------------------|:------:|:--------:|:-------:|:-----------:|:-----:|
| Random Forest       | ✓      |          | ✓       | ✓           |       |
| Dense Deep Learning | ✓      |          | ✓       |             | ✓     |
| RNN LSTM            | ✓      |          |         |             |       |

### Using a saved model

```python
import joblib
import pandas as pd

model = joblib.load("randomForest_model.sav")
labels = pd.read_csv("Target_Values.csv", header=None, names=["label", "code"])

prediction = model.predict(new_X)                     # new_X: same selected columns, same preprocessing
print(labels.set_index("code").loc[prediction, "label"])
```

New data must contain the same selected columns, in the same order, and go through the same preprocessing that was used in training.

## Known limitations

- **Keep Encode ticked.** `Target_Values.csv` is only created when label encoding is on. If you untick it, training fails.
- **Standardize and Scale do not change the data yet.** In `pre_process.py`, the helpers rebuild the DataFrame from the original `array` instead of `data_rescaled`.
- **Feature selection needs non-negative numbers.** The chi-squared test fails on negative values, such as standardized data.
- **Keras models are saved with joblib.** This can break across TensorFlow versions. For those models, `model.save("model.keras")` is the more reliable option.
- **The RNN LSTM model gets 2-D input.** The data is not reshaped to the `(samples, features, 1)` shape the LSTM expects.
- **Two-class targets use softmax on one output.** That output is always 1. With `binary_crossentropy`, the last layer should use `sigmoid`.

## Author

Md Riad Arifin

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
