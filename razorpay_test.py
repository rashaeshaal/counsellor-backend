import razorpay
from decouple import config

# It is recommended to store your Razorpay API keys in environment variables
# and use a library like `python-decouple` to access them securely.
# This ensures that your keys are not hard-coded in your application.
#
# To set up your environment variables, you can create a `.env` file
# in your project's root directory with the following content:
#
# RAZORPAY_KEY_ID=your_key_id
# RAZORPAY_KEY_SECRET=your_key_secret
#
# Make sure to replace `your_key_id` and `your_key_secret` with your actual
# Razorpay API keys.

# Initialize the Razorpay client with your API keys from environment variables.
# Using `config` from `python-decouple` allows you to access these variables
# without exposing them in your code.
client = razorpay.Client(auth=(config('RAZORPAY_KEY_ID'), config('RAZORPAY_KEY_SECRET')))

# Print out the attributes and methods of the client object to inspect its contents.
# This is a useful debugging step to verify that the object has been initialized
# correctly and to see what functionalities are available.
print(dir(client))

# Define the contact data for creating a new contact.
# This data includes the contact's name, email, and phone number,
# which are essential for identifying the contact in Razorpay.
contact_data = {
    'name': 'Test Contact',
    'email': 'test@example.com',
    'contact': '9999999999'
}

try:
    # Attempt to create a new contact using the `client.contact.create` method.
    # This method sends a request to the Razorpay API to create a new contact
    # with the provided data.
    contact = client.contact.create(contact_data)
    
    # If the contact is created successfully, print a success message
    # along with the contact details. This helps in verifying that the
    # contact was created as expected.
    print(f"Successfully created contact: {contact}")

except Exception as e:
    # If an error occurs during contact creation, catch the exception
    # and print an informative error message. This is crucial for debugging
    # and understanding what went wrong.
    print(f"Error creating contact: {e}")