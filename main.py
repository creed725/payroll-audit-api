from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import numpy as np

app = FastAPI()

# Enable CORS so your Netlify frontend can pull data securely
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/audit-summary")
def run_payroll_audit():
    np.random.seed(42)
    records = 50
    departments = ['Tech Support', 'Human Resources', 'Logistics', 'Finance']
    
    data = []
    for i in range(records):
        base_pay = float(np.random.randint(3500, 5500))
        # Inject a small processing discrepancy into record #12 for testing
        variance = 320.00 if i == 12 else 0.00
        actual_paid = base_pay + variance
        
        data.append({
            "employee_id": f"EMP-{i+2000}",
            "department": np.random.choice(departments),
            "expected_pay": base_pay,
            "actual_pay": actual_paid,
            "variance": variance
        })
        
    df = pd.DataFrame(data)
    exceptions = df[df['variance'] != 0.0].to_dict(orient='records')
    
    return {
        "status": "success",
        "metrics": {
            "total_evaluated": len(df),
            "total_discrepancies": len(exceptions),
            "gross_expenditure": float(df['actual_pay'].sum())
        },
        "anomalies": exceptions
    }