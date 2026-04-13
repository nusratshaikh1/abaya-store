import streamlit as st

# ---------------- PAGE SETUP ----------------
st.set_page_config(page_title="Abaya Store", layout="wide")

st.title("Abaya Store")
st.write("Elegant collection of abayas")

# ---------------- PRODUCTS ----------------
products = [
    {"id": 1, "name": "Classic Black Abaya", "price": 1200},
    {"id": 2, "name": "Embroidered Abaya", "price": 1500},
    {"id": 3, "name": "Open Front Abaya", "price": 1300},
    {"id": 4, "name": "Luxury Silk Abaya", "price": 2000},
]

# ---------------- SESSION STATE ----------------
if "cart" not in st.session_state:
    st.session_state.cart = []

# ---------------- MENU ----------------
menu = st.sidebar.selectbox(
    "Navigation",
    ["Home", "Products", "Cart"]
)

# ---------------- HOME ----------------
if menu == "Home":
    st.header("Welcome to Abaya Store")
    st.write("Browse our latest collection and shop easily.")

# ---------------- PRODUCTS ----------------
if menu == "Products":
    st.header("Available Abayas")

    for product in products:
        col1, col2, col3 = st.columns([3, 1, 1])

        with col1:
            st.subheader(product["name"])
            st.write(f"Price: ₹{product['price']}")

        with col2:
            qty = st.number_input(
                "Qty",
                min_value=1,
                max_value=10,
                key=f"qty_{product['id']}"
            )

        with col3:
            if st.button("Add to Cart", key=f"btn_{product['id']}"):
                st.session_state.cart.append({
                    "name": product["name"],
                    "price": product["price"],
                    "qty": qty
                })
                st.success("Added to cart")

# ---------------- CART ----------------
if menu == "Cart":
    st.header("Your Cart")

    if not st.session_state.cart:
        st.write("Cart is empty")
    else:
        total = 0

        for item in st.session_state.cart:
            st.write(f"{item['name']} | Qty: {item['qty']} | ₹{item['price'] * item['qty']}")
            total += item["price"] * item["qty"]

        st.subheader(f"Total: ₹{total}")

        if st.button("Checkout"):
            st.success("Order placed successfully")
            st.session_state.cart = []