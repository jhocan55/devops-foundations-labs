#!/bin/bash

# Define the array of boards to read
my_array=("rtx3060" "rtx3070" "rtx3080" "rtx3090" "rx6700")

# Get the current month and year
current_month=$(date +%m)
current_year=$(date +%Y)

# Define the start and end of the 14-month period
start_year=2025        # current year
start_month=1          # January of the current year
end_year=2026          # The next year
end_month=2            # February of the next year that is the "soutenance"

# Check if the current date falls within the 14-month period
# from january of this year to february of the next year
if [[ ($current_year -eq $start_year && $current_month -ge $start_month) || ($current_year -eq $end_year && $current_month -le $end_month) ]]; then
    # Function to read and log board values
    read_values_boards() {
        # Add the current date at beginning
        echo "$(date)" >> ~/exam_CASTANEDA/exam_bash/sales.txt

        # Iterate over the array of boards
        for board in "${my_array[@]}"
        do
            # Fetch sales data and format the output
            sales=$(curl -s "http://0.0.0.0:5000/$board")
            echo "$board:$sales" >> ~/exam_CASTANEDA/exam_bash/sales.txt
        done
    }

    # Call the function
    read_values_boards
else
    echo "Script skipped: Outside the defined 14-month period."
fi
