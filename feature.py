def clean_data(data):
	cleaned_data = []
	for item in data:
		if item:
			cleaned_data.append(item.strip())
	return cleaned_data

records=[" Tanu ", "", " Rahul ", "", " Priya "]
result=clean_data(records)
print("Cleaned Data:", result)
