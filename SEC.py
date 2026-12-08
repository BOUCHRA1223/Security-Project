#Define the assets

assets = [
"Patient Record",
"User Account",
"Workstation"
]

print("Hospital Assets:")
for asset in assets:
    print(asset)

#  Define threats and consequences

risks = [

{"asset": "Patient Record",
"threat": "Unauthorized Access",
"consequence": "Patient Privacy Violation",
"likelihood": 3,
"impact": 3,
"solution": "Access Control and Encryption"},

{"asset": "Patient Record",
"threat": "Data Modification",
"consequence": "Incorrect Medical Information",
"likelihood": 2,
"impact": 3,
"solution": "Audit Logs and Data Validation"},

{"asset": "Patient Record",
"threat": "Data Loss",
"consequence": "Loss of Medical Records",
"likelihood": 2,
"impact": 3,
"solution": "Regular Backups"},

{"asset": "User Account",
"threat": "Password Theft",
"consequence": "Unauthorized Account Access",
"likelihood": 2,
"impact": 3,
"solution": "Multi-Factor Authentication (MFA)"},

{"asset": "User Account",
"threat": "Phishing Attack",
"consequence": "Account Compromise",
"likelihood": 2,
"impact": 3,
"solution": "Employee Security Awareness Training"},

{"asset": "User Account",
"threat": "Weak Password",
"consequence": "Unauthorized Use of Patient Data",
"likelihood": 3,
"impact": 3,
"solution": "Strong Password Policy"},

{"asset": "Workstation",
"threat": "Malware Infection",
"consequence": "Data Loss",
"likelihood": 2,
"impact": 3,
"solution": "Antivirus Software"},

{"asset": "Workstation",
"threat": "Hardware Failure",
"consequence": "Work Interruption",
"likelihood": 2,
"impact": 3,
"solution": "Regular Maintenance"},

{"asset": "Workstation",
"threat": "Unauthorized Physical Access",
"consequence": "Data Theft",
"likelihood": 1,
"impact": 3,
"solution": "Physical Access Control"}
]
#  Calculate Risk Score

def calculate_risk(likelihood, impact):
    return likelihood * impact

#  Determine Risk Level

def get_risk_level(score):

   if score >= 6:
      return "High"

   elif score >= 3:
      return "Medium"
   else:
      return "Low"

# Security Recommendations

def get_recommendation(level, solution):

    if level == "High":
       return solution + " - Immediate Action Required"

    elif level == "Medium":
       return solution + " - Improve Security"

    else:
       return solution + " - Regular Monitoring" 

def get_score(risk):
   return risk["score"]
for risk in risks:
    risk["score"] = calculate_risk(risk["likelihood"],risk["impact"])

risks.sort(key=get_score, reverse=True)

print("\n===== SCENARIO 1: NORMAL SITUATION =====")
for risk in risks:
    score = calculate_risk(risk["likelihood"],risk["impact"])
    level = get_risk_level(score)
    recommendation = get_recommendation(level, risk["solution"])
    print("\nAsset:", risk["asset"])
    print("Threat:", risk["threat"])
    print("Consequence:", risk["consequence"])
    print("Likelihood:", risk["likelihood"])
    print("Impact:", risk["impact"])
    print("Asset:", risk["asset"])
    print("Threat:", risk["threat"])
    print("Risk Score:", score)
    print("Risk Level:", level)
    print("Solution:", risk["solution"])
    print("Recommendation:",recommendation)
    print("RISK RANKING (Highest to Lowest)")
    print("----------------------")


# Scenario 2: Cyberattack

print("\n===== SCENARIO 2: CYBERATTACK =====")

attack_risks = [risk.copy() for risk in risks]

for risk in attack_risks:

    if risk["threat"] in ["Phishing Attack", "Malware Infection",
                           "Password Theft", "Data Modification"]:
       risk["likelihood"] = 3

       risk["score"] = calculate_risk(risk["likelihood"], risk["impact"])

attack_risks.sort(key=get_score, reverse=True)

for risk in attack_risks:
    print(risk["threat"], ":", risk["score"],"-", get_risk_level(risk["score"]))

# Scenario 3: After Security Improvements

print("\n===== SCENARIO 3: AFTER SECURITY IMPROVEMENTS =====")

improved_risks = [risk.copy() for risk in risks]

for risk in improved_risks:
    risk["likelihood"] = 1

    risk["score"] = calculate_risk(risk["likelihood"], risk["impact"])

improved_risks.sort(key=get_score, reverse=True)

for risk in improved_risks:
    print(risk["threat"], ":", risk["score"],"-", get_risk_level(risk["score"]))