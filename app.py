import streamlit as st
import re

# Page configuration
st.set_page_config(page_title="User Registration", page_icon="📝", layout="centered")

# Title and description
st.title("📝 User Registration Form")
st.markdown("Please fill in your details below")

# Create the form
with st.form("user_registration_form"):
    st.subheader("Personal Information")
    
    # Username
    username = st.text_input(
        "Username*",
        placeholder="Enter your username",
        help="Choose a unique username"
    )
    
    # First Name
    first_name = st.text_input(
        "First Name*",
        placeholder="Enter your first name"
    )
    
    # Last Name
    last_name = st.text_input(
        "Last Name*",
        placeholder="Enter your last name"
    )
    
    # Email
    email = st.text_input(
        "Email Address*",
        placeholder="example@email.com"
    )
    
    # Phone Number
    phone_number = st.text_input(
        "Phone Number*",
        placeholder="+91 1234567890"
    )
    
    # Submit button
    submitted = st.form_submit_button("Submit", use_container_width=True)
    
    if submitted:
        # Validation
        errors = []
        
        if not username:
            errors.append("Username is required")
        
        if not first_name:
            errors.append("First name is required")
        
        if not last_name:
            errors.append("Last name is required")
        
        if not email:
            errors.append("Email is required")
        elif not re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', email):
            errors.append("Please enter a valid email address")
        
        if not phone_number:
            errors.append("Phone number is required")
        elif not re.match(r'^[\+]?[(]?[0-9]{1,4}[)]?[-\s\.]?[(]?[0-9]{1,4}[)]?[-\s\.]?[0-9]{4,10}$', phone_number):
            errors.append("Please enter a valid phone number")
        
        # Display results
        if errors:
            for error in errors:
                st.error(error)
        else:
            st.success("✅ Registration Successful!")
            
            # Display submitted data
            st.subheader("Submitted Information:")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.write("**Username:**", username)
                st.write("**First Name:**", first_name)
                st.write("**Last Name:**", last_name)
            
            with col2:
                st.write("**Email:**", email)
                st.write("**Phone Number:**", phone_number)
            
            # You can add code here to save to database or file
            st.balloons()

# Footer
st.markdown("---")
st.markdown("*All fields marked with * are required")