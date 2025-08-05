from flask import Flask, render_template
import pandas as pd

app = Flask(__name__)

@app.route('/')
def index():

    df = pd.read_csv('models/weather.csv')
    df.columns = df.columns.str.strip()

    df = df.rename(columns={
        "Data.Temperature.Avg Temp": "Temperature",
        "Data.Precipitation": "Rainfall",
        "Date.Full": "Date"
    })

    hottest = df[df['Temperature'] == df['Temperature'].max()].iloc[0]
    coldest = df[df['Temperature'] == df['Temperature'].min()].iloc[0]
    rainy_days = len(df[df['Rainfall'] > 0])
    avg_temp = round(df['Temperature'].mean(), 2)

    return render_template('index.html',
                           hottest=hottest,
                           coldest=coldest,
                           rainy_days=rainy_days,
                           avg_temp=avg_temp)

if __name__ == '__main__':
    app.run(debug=True)
