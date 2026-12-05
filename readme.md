# Protective Workwear Fabric Advisor

**Roll No.:** 25TE095  
**Department:** Textile Engineering  
**Project Type:** Streamlit Web Application

## Project Overview

The Protective Workwear Fabric Advisor is an educational web application designed to help users understand which textile features may be suitable for different workplace hazards.

The user selects a workplace hazard, workplace type, and expected exposure level. The application then displays relevant protective textile features, examples, and important selection checks.

## Main Features

- Select from four workplace hazards:
  - Heat
  - Chemical Splash
  - Rain
  - Low Visibility
- Select a workplace environment.
- Select the expected exposure level.
- Generate hazard-based textile feature recommendations.
- View examples and important safety considerations.
- Simple, responsive Streamlit interface.

## Technologies Used

- Python
- Streamlit

## Project Files

```text
Protective_Workwear_Fabric_Advisor/
│
├── app.py
├── requirements.txt
└── README.md
```

## Run the Application Locally

1. Install Python on your computer.
2. Download or clone this GitHub repository.
3. Open a terminal in the project folder.
4. Install the required library:

```bash
pip install -r requirements.txt
```

5. Start the Streamlit application:

```bash
streamlit run app.py
```

The application will open in your web browser.

## Deploy on Streamlit Community Cloud

1. Sign in to GitHub and create a new repository.
2. Upload `app.py`, `requirements.txt`, and `README.md`.
3. Open [Streamlit Community Cloud](https://share.streamlit.io/).
4. Sign in using your GitHub account.
5. Select **Create app** and choose your repository.
6. Set the main file path to `app.py`.
7. Click **Deploy**.

Streamlit will install the dependencies from `requirements.txt` and run the application.

## Educational Disclaimer

This application provides general educational information about protective textile features. It is not a certified PPE selection tool and does not replace a workplace risk assessment, manufacturer guidance, applicable standards, or advice from a qualified safety professional. Chemical protection must be checked against the exact chemical and exposure conditions.
