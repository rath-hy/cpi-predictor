import gradio as gr
import torch

saved = torch.load("model.pth")

coeffs = saved["coeffs"]
maxes = saved["maxes"]

def predict(child_mortality, gdp_per_capita):

    x0 = 1
    x1 = child_mortality / maxes["child_mortality"]
    x2 = gdp_per_capita / maxes["gdp_per_capita"]

    pred = (
        coeffs[0] * x0 +
        coeffs[1] * x1 +
        coeffs[2] * x2
    )

    return float(pred)

demo = gr.Interface(
    fn=predict,
    inputs=[
        gr.Number(label="Child Mortality"),
        gr.Number(label="GDP per Capita")
    ],
    outputs=gr.Number(label="Predicted CPI"),
    title="CPI Predictor"
)

demo.launch()