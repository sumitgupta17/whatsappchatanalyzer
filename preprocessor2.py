import re
import pandas as pd

def preprocess(data):
    data = data.replace('\u200e', '').replace('\u202f', '').strip()

    # Regular expression to parse WhatsApp messages and actions
    pattern = r'(\d{1,2}/\d{1,2}/\d{2,4}), (\d{1,2}:\d{2}) - (.*?)(?:: (.*)| added .*| created group .*| joined using this group.*|: <Media omitted>|: This message was deleted)?$'

    # Extract matches using re.findall
    matches = re.findall(pattern, data, re.MULTILINE)

    # Create a DataFrame from extracted data
    df = pd.DataFrame(matches, columns=['Date', 'Time', 'Sender', 'Message'])

    # Fill missing messages with 'N/A'
    df['Message'].fillna('N/A', inplace=True)
    df['Message'].replace('', 'N/A', inplace=True)

    # Convert Date and Time to datetime for better handling
    df['Timestamp'] = pd.to_datetime(df['Date'] + ' ' + df['Time'], format='%m/%d/%y %H:%M')

    # Drop unnecessary columns
    df.drop(['Date', 'Time'], axis=1, inplace=True)

    # Remove rows where Message is 'N/A'
    df = df[df['Message'] != 'N/A']

    # Reorder columns
    df = df[['Timestamp', 'Sender', 'Message']]

    df['year'] = df['Timestamp'].dt.year
    df['date'] = df['Timestamp'].dt.date
    df['month_num'] = df['Timestamp'].dt.month
    df['month'] = df['Timestamp'].dt.month_name()
    df['day'] = df['Timestamp'].dt.day
    df['day_name'] = df['Timestamp'].dt.day_name()
    df['hour'] = df['Timestamp'].dt.hour
    df['minute'] = df['Timestamp'].dt.minute
    df['Message'].replace('', 'N/A', inplace=True)
    period = []
    for hour in df[['day_name','hour']]['hour']:
        if hour == 23:
            period.append(str(hour) + "-" +str('00'))
        elif hour == 0:
            period.append(str('00') + "-" + str(hour+1))
        else:
            period.append(str(hour) + "-" + str(hour+1))

    df['period'] = period
    return df

    return df