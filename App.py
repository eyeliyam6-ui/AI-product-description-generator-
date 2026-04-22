# 1. Setup - Use a Sidebar for the API Key (Professional for selling)
st.set_page_config(page_title="AI Product Pro", page_icon="🛍️")
st.sidebar.title("Settings")
api_key = st.sidebar.text_input("Enter OpenAI API Key", type="password")

st.title("🛍️ AI Product Description Generator")
st.write("Generate high-converting descriptions for Daraz, Shopify, or Amazon in seconds.")

# 2. User Input Fields
col1, col2 = st.columns(2)

with col1:
    product_name = st.text_input("Product Name", placeholder="e.g. Thermal Flask")
    keywords = st.text_area("Key Features (comma separated)", placeholder="e.g. 500ml, Matte Finish, 12h Hot/Cold")

with col2:
    tone = st.selectbox("Description Tone", ["Professional", "Persuasive", "Minimalist", "Funny"])
    platform = st.selectbox("Target Platform", ["Daraz", "Amazon", "Social Media", "General Store"])

# 3. Generation Logic
if st.button("Generate Description ✨"):
    if not api_key:
        st.error("Please enter your OpenAI API Key in the sidebar!")
    elif not product_name:
        st.warning("Please enter a product name.")
    else:
        try:
            client = OpenAI(api_key=api_key)
            
            # Professional Prompt Engineering
            prompt = f"""
            Write a highly optimized product description for {platform}.
            Product: {product_name}
            Key Features: {keywords}
            Tone: {tone}
            
            Include:
            1. A catchy Headline.
            2. 3-5 Bullet points of benefits.
            3. A short 'Why Buy This' paragraph.
            4. SEO Keywords for {platform} search ranking.
            """

            with st.spinner('Writing your description...'):
                response = client.chat.completions.create(
                    model="gpt-4o",
                    messages=[{"role": "user", "content": prompt}]
                )
                
                result = response.choices[0].message.content
                
                st.success("Done!")
                st.markdown("---")
                st.markdown(result)
                
                # Copy Button (Standard for 2026 Apps)
                st.button("Copy to Clipboard", on_click=lambda: st.write("Copying feature requires deployment!"))

        except Exception as e:
            st.error(f"An error occurred: {e}")

# 4. Footer for the Buyer
st.markdown("---")
st.caption("Powered by AI • Built for E-commerce Sellers")
