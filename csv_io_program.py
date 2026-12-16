from csv import reader, writer

##
#
#  Most spreadsheet applications store their data in proprietary file formats
#  that cannot be accessed directly by other programs.
#  Fortunately, most can save a copy of the data in a portable format
#  known as CSV (Comma-Separated Values).
#  .......
#  A CSV file is simply a text file in which each row of the spreadsheet
#  is stored as a line of text. 
#  The data values in each row are separated by commas, like:
#  "item_name1", "amount1", "unit_price1"
#  "item_name2", "amount2", "unit_price2"
# 
#  For Example:
#  "Tomatoes", 4, 1.99
#  "Blueberries", 1, 4.99

# Prompt the user for the input and output file names.
csv_infile_name = "items.csv"
csv_outfile_name = "produce_table.csv"

# Open the input and output files.
input_file = open(csv_infile_name, "r")
output_file = open(csv_outfile_name, "w")

# Create a CSV reader and writer
csv_reader = reader(input_file)
csv_writer = writer(output_file)

# Create counters and sum totals
total = 0.0
total_items = 0

# Write the header for the csv file
csv_writer.writerow(["Items", "Amount", "Unit", "Price"])

# Skip Header in input file and print it to display console.
print("-------- I  N  P  U  T    F   I  L  E  ---------")
old_header = next(csv_reader)
print(old_header)

# Use the "writerow" method to add a row of data to the file
for row in csv_reader:
   # Show row in file.
   print(row)
      
   # Extract the three data fields from splitting up the line items.
   item = row[0]
   amount = int(row[1])
   price = float(row[2])
   item_price = float(amount * price)

   # Increment the total.
   total_items = total_items + amount
   total = total + item_price
   
   # Write the output to CSV formatted file.
   csv_writer.writerow([item, amount, price, item_price])

# Skip a row in the CSV File
csv_writer.writerow([])

# Write the output to CSV formatted file.
csv_writer.writerow(["Total ", total_items, "    ",  total])

# Close the files.
input_file.close()
output_file.close()
