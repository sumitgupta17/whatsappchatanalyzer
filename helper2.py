from urlextract import URLExtract
from wordcloud import WordCloud
import pandas as pd
from collections import Counter
import emoji
import seaborn as sns

extract = URLExtract()
def fetch_stats(selected_user,df):

    if selected_user != 'Overall':
        df = df[df['Sender'] == selected_user]

    num_messages = df.shape[0]
    words = []
    for message in df['Message']:
        words.extend(message.split())

    # fetch number of media message

    num_media_messages = df[df['Message'] == '<Media omitted>'].shape[0]

    links = []

    for message in df['Message']:
        links.extend(extract.find_urls(message))

    return num_messages, len(words),num_media_messages,len(links)

def most_busy_users(df):
    x = df['Sender'].value_counts().head()
    df = round((df['Sender'].value_counts() / df.shape[0]) * 100, 2).reset_index().rename(columns={'count': 'percent'})
    return x,df
def create_wordcloud(selected_user,df):

    f = open('stop_hinglish.txt', 'r')
    stop_words = f.read().splitlines()  # Split stop words into a list
    f.close()

    if selected_user != 'Overall':
        df = df[df['Sender'] == selected_user]

    temp = df[df['Message'] != '<Media omitted>']
    def remove_stop_words(message):
        y = []
        for word in message.lower().split():
            if word not in stop_words:
                y.append(word)
            return " ".join(y)
    wc = WordCloud(width = 500,height = 500,min_font_size = 10,background_color='white')
    temp['Message'] = temp['Message'].apply(remove_stop_words)
    df_wc= wc.generate(temp['Message'].str.cat(sep=" "))
    return df_wc


def most_common_words(selected_user, df):
    f = open('stop_hinglish.txt', 'r')
    stop_words = f.read().splitlines()  # Split stop words into a list
    f.close()

    if selected_user != 'Overall':
        df = df[df['Sender'] == selected_user]

    temp = df[df['Message'] != '<Media omitted>']

    words = []

    for message in temp['Message']:
        for word in message.lower().split():
            if word not in stop_words:
                words.append(word)  # Fixed this line

    most_common_df = pd.DataFrame(Counter(words).most_common(20), columns=['Word', 'Count'])

    return most_common_df

def emoji_helper(selected_user,df):
    if selected_user != 'Overall':
        df = df[df['Sender'] == selected_user]

    emojis = []
    for message in df['Message']:
        emojis.extend([c for c in message if emoji.is_emoji(c)])

    emoji_df = pd.DataFrame(Counter(emojis).most_common(len(Counter(emojis))), columns=['emojis', 'Count'])

    return emoji_df

def monthly_timeline(selected_user,df):
    if selected_user != 'Overall':
        df = df[df['Sender'] == selected_user]

    timeline = df.groupby(['year', 'month_num', 'month']).count()['Message'].reset_index()
    time = []
    for i in range(timeline.shape[0]):
        time.append(timeline['month'][i] + "-" + str(timeline['year'][i]))

    timeline['time'] = time

    return timeline
def daily_timeline(selected_user,df):
    if selected_user != 'Overall':
        df = df[df['Sender'] == selected_user]
    daily_timeline = df.groupby('date').count()['Message'].reset_index()

    return daily_timeline

def week_activity_map(selected_user,df):
    if selected_user != 'Overall':
        df = df[df['Sender'] == selected_user]
    return df['day_name'].value_counts().reset_index()

def month_activity_map(selected_user,df):
    if selected_user != 'Overall':
        df = df[df['Sender'] == selected_user]
    return df['month'].value_counts().reset_index()
def activity_heatmap(selected_user,df):
    if selected_user != 'Overall':
        df = df[df['Sender'] == selected_user]
    activity_hmap = df.pivot_table(index = 'day_name',columns='period',values='Message',aggfunc='count').fillna(0)
    return activity_hmap






