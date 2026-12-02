
# Open the file and read its content
with open("sample.txt", "r") as file:
    content = file.read()

# Replace Python with Java
new_content = content.replace("Python", "Java")

# Write the updated content into the file
with open("sample.txt", "w") as file:
    file.write(new_content)

print("Word replaced successfully!")

# Display updated content
print("Updated file content:")
print(new_content)
