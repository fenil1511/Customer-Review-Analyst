import pandas as pd
import numpy as np

df = pd.read_csv(
    '/run/media/unknown/3AEA5E96EA5E4E6F/programing/pandas projects/customer_review/csv_file/customer_reviews.csv',
    dtype='string'
)

df2 = pd.read_csv(
    '/run/media/unknown/3AEA5E96EA5E4E6F/programing/pandas projects/customer_review/csv_file/product_master.csv',
    dtype='string'
)

df = df.drop_duplicates()

dup = df[df.duplicated(subset='review_id', keep=False)]

product_dup = df2[
    df2.duplicated(subset='product_id', keep=False)
]

text_cols = [
    'product_name', 'city', 'category', 'channel',
    'payment_mode', 'courier', 'return_status', 'review_text'
]

for col in text_cols:
    df[col] = df[col].str.lower().str.strip()

df['city'] = df['city'].replace({
    'amdavad': 'ahmedabad',
    'bombay': 'mumbai',
    'bengaluru': 'bangalore'
})

df['channel'] = df['channel'].replace({
    'web': 'website',
    'app': 'mobile app'
})

df['payment_mode'] = df['payment_mode'].replace({
    'cash on delivery': 'cod',
    'credit card': 'card'
})

df['courier'] = df['courier'].replace({
    'bluedart': 'blue dart',
    'ecom express': 'ecom'
})

df['return_status'] = df['return_status'].replace({
    'return': 'returned',
    'n': 'no',
    'rto': 'return to origin',
    'replaced': 'product replaced'
})

df['price'] = (
    df['price']
    .str.replace(',', '', regex=False)
    .str.replace(r'[^0-9.-]', '', regex=True)
)

df['price'] = pd.to_numeric(df['price'], errors='coerce')

df['review_date'] = pd.to_datetime(
    df['review_date'],
    format='mixed',
    errors='coerce'
)

rating = df['rating'].str.strip()

rating = rating.str.replace(
    r'^(\d+)\s*/\s*\d+$',
    r'\1',
    regex=True
)

rating = rating.str.replace(
    r'^(\d)(\d)$',
    r'\1.\2',
    regex=True
)

df['rating'] = pd.to_numeric(rating, errors='coerce')

df.loc[~df['rating'].between(0, 5), 'rating'] = np.nan

mapping = {
    'y': 'yes',
    'n': 'no',
    '1': 'yes',
    '0': 'no'
}

df['verified_purchase'] = (
    df['verified_purchase']
    .str.strip()
    .str.lower()
    .replace(mapping)
)

df['discount'] = (
    df['discount']
    .str.replace('%', '', regex=False)
    .str.strip()
    .replace({'0.1': '10'})
)

df['discount'] = pd.to_numeric(
    df['discount'],
    errors='coerce'
)

df.loc[
    ~df['discount'].between(0, 100),
    'discount'
] = np.nan

df['seller_id'] = (
    df['seller_id']
    .str.strip()
    .str.upper()
    .str.replace(r'[^A-Z0-9]', '', regex=True)
)

mapping = {
    'returned': 'returned',
    'return to origin': 'Return to Origin',
    'no': 'Not returned',
    'product replaced': 'Product replaced'
}

df['return_status'] = df['return_status'].replace(mapping)

df['customer_age'] = pd.to_numeric(
    df['customer_age'],
    errors='coerce'
)

df.loc[
    (df['customer_age'] > 90) |
    (df['customer_age'] <= 0),
    'customer_age'
] = np.nan

df['support_ticket'] = (
    df['support_ticket']
    .str.strip()
    .str.upper()
    .str.replace(r'^TKT\s+', 'TKT-', regex=True)
    .str.replace(r'^T-+', 'TKT-', regex=True)
    .str.replace(r'\bCLOSED\b', 'Closed', regex=True)
)

df['quantity'] = (
    df['quantity']
    .str.strip()
    .str.lower()
    .replace({
        'one': '1',
        'two': '2',
        'three': '3',
        'four': '4',
        'five': '5'
    })
)

df['quantity'] = pd.to_numeric(
    df['quantity'],
    errors='coerce'
)

df2['product_id'] = (
    df2['product_id']
    .str.strip()
    .str.upper()
    .str.replace(r'[^A-Z0-9]', '', regex=True)
)

for col in ['list_price', 'cost_price']:
    df2[col] = (
        df2[col]
        .str.replace(',', '', regex=False)
        .str.replace(r'[^0-9.-]', '', regex=True)
    )

    df2[col] = pd.to_numeric(
        df2[col],
        errors='coerce'
    )

df = df.merge(
    df2[['product_id', 'list_price', 'cost_price']],
    on='product_id',
    how='left',
    validate='many_to_one'
)

df['price'] = df['price'].fillna(df['list_price'])

df['refund_amount'] = (
    df['refund_amount']
    .str.replace('₹', '', regex=False)
    .str.replace(',', '', regex=False)
    .str.strip()
)

df.loc[df['refund_amount'] == '-', 'refund_amount'] = np.nan

df['refund_amount'] = (
    df['refund_amount']
    .str.replace(r'[^0-9.-]', '', regex=True)
)

df.loc[
    df['refund_amount'] == '999999',
    'refund_amount'
] = np.nan

df['refund_amount'] = pd.to_numeric(
    df['refund_amount'],
    errors='coerce'
)

numeric_cols = [
    'price',
    'rating',
    'quantity',
    'discount',
    'refund_amount',
    'helpful_votes',
    'customer_age'
]

for col in numeric_cols:
    df[col] = pd.to_numeric(
        df[col],
        errors='coerce'
    )

df.to_csv('Clean_Data/customer_reviews_cleaned.csv', index=False)

