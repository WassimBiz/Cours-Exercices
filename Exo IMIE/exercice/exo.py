from fastapi import FastAPI
import pandas as pd

app = FastAPI()
table = pd.read_csv("kz.csv")

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/order/{order_id}")
def read_order(order_id: int):
    return table.loc[table['order_id'] == order_id].to_dict(orient='records')

@app.get("/sales-by-brand")
def sales_by_brand():
    sales_counts = table['brand'].value_counts().to_dict()
    return sales_counts

@app.get("/sub-categories")
def sub_categories():
    sub_categories = table['category_code'].unique()
    return {"sub_categories": sub_categories}

@app.get("/sales-by-sub-category/{sub_category}")
def sales_by_sub_category(sub_category: str):
    sub_category_sales = table.loc[table['category_code'] == sub_category]
    return sub_category_sales.to_dict(orient='records')
