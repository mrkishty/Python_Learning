import streamlit as st
import ollama
import json
from duckduckgo_search import DDGS

st.set_page_config(page_title="AI Product Editor", layout="wide")
st.title("🛍️ Gemma 4 Product Intelligence & Editor")

# মডেল সিলেক্ট
model_name = "gemma4:e2b"

if "editable_data" not in st.session_state:
    st.session_state.editable_data = None

col1, col2 = st.columns([1, 1])

with col1:
    uploaded_file = st.file_uploader("প্রোডাক্টের ছবি দিন...", type=['png', 'jpg', 'jpeg'])
    if uploaded_file:
        st.image(uploaded_file, caption='আপলোড করা ইমেজ', use_container_width=True)
        if st.button("Generate & Edit Info"):
            with st.spinner("Gemma 4 কাজ করছে..."):
                # ১. ইমেজ থেকে নাম বের করা
                res = ollama.chat(model=model_name, messages=[{
                    'role': 'user', 'content': 'Identify product name and brand briefly.',
                    'images': [uploaded_file.getvalue()]
                }])
                query = res['message']['content']

                # ২. ওয়েব সার্চ
                search_results = ""
                with DDGS() as ddgs:
                    for r in ddgs.text(query, max_results=2):
                        search_results += r['body']

                # ৩. JSON তৈরি
                json_prompt = f"Context: {search_results}. Create JSON for {query} with keys: product_name, brand, price(in bdt), description. Return ONLY JSON."
                final_res = ollama.chat(model=model_name, messages=[{'role': 'user', 'content': json_prompt}])
                
                try:
                    # এআই-এর টেক্সট থেকে JSON পার্স করা
                    clean_json = final_res['message']['content'].strip()
                    # যদি এআই ```json ... ``` দিয়ে দেয় সেটা ক্লিন করা
                    if "```json" in clean_json:
                        clean_json = clean_json.split("```json")[1].split("```")[0].strip()
                    
                    st.session_state.editable_data = json.loads(clean_json)
                except Exception as e:
                    st.error("JSON পার্স করতে সমস্যা হয়েছে। এআই সঠিক ফরম্যাটে ডাটা দেয়নি।")

with col2:
    if st.session_state.editable_data:
        st.subheader("📝 Edit Product Information")
        
        # ডিকশনারি থেকে ইনপুট ফিল্ড তৈরি
        updated_values = {}
        for key, value in st.session_state.editable_data.items():
            # কি-ওয়ার্ডগুলো সুন্দর করে দেখানোর জন্য টাইটেল কেস করা
            label = key.replace("_", " ").title()
            
            if isinstance(value, list):
                # লিস্ট হলে কমা দিয়ে টেক্সট এরিয়াতে দেখানো
                list_str = ", ".join(value)
                new_val = st.text_area(label, value=list_str)
                updated_values[key] = [item.strip() for item in new_val.split(",")]
            else:
                new_val = st.text_input(label, value=str(value))
                updated_values[key] = new_val

        # সেভ বাটন
        if st.button("Save Changes"):
            st.session_state.editable_data = updated_values
            st.success("তথ্য আপডেট করা হয়েছে!")
            st.json(st.session_state.editable_data)