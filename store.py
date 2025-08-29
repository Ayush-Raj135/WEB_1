print("hello world")


mark = ("x=100 , y=20 ,t=6 ,r=50")
print("mark")

def display_codes(category):
    if category == "Game code":



category = st.radio("select a categry", ["category1", "cateory2", "category4"])

if category == "category1":
    button = st.button("DONE")
if button:
    st.code("""mark = ("x=100 , y=20 ,t=6 ,r=50")
print("mark")
""")

elif category == "category2":
    st.write("the ayush")

    # File upload
uploaded_file = st.file_uploader("csv.csv")

if uploaded_file is not None:
    #file read
    file_contents = uploaded_file.read()
    st.write("File uploaded successfully!")

