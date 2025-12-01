import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import streamlit as st
import seaborn as sns
from streamlit import pyplot

import preprocessor2
import helper2
import matplotlib.pyplot as plt
st.sidebar.title("Whatsapp Chat Analyzer")
uploaded_file = st.sidebar.file_uploader("Choose a file")
if uploaded_file is not None:
    bytes_data = uploaded_file.getvalue()
    data = bytes_data.decode("utf-8")
    df = preprocessor2.preprocess(data)


    #fetch unique user
    user_list = df['Sender'].unique().tolist()
    user_list.sort()

    user_list.insert(0,"Overall")

    selected_user = st.sidebar.selectbox("Show analysis wrt ",user_list)

    if st.sidebar.button("Show Analysis"):
        st.title("Top Statistics")
        num_messages,words,num_media_messages,num_links = helper2.fetch_stats(selected_user,df)
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.header("Total Messages")
            st.title(num_messages)
        with col2:
            st.header("Total Words")
            st.title(words)
        with col3:
            st.header("Media Shared")
            st.title(num_media_messages)
        with col4:
            st.header("Links Shared")
            st.title(num_links)

        # Monthly Timeline
        st.title("Monthly Timeline")
        timeline = helper2.monthly_timeline(selected_user,df)
        fig,ax = plt.subplots()
        ax.plot(timeline['time'],timeline['Message'],color = 'green')
        plt.xticks(rotation = 'vertical')
        st.pyplot(fig)

        # daily Timeline
        st.title("Daily Timeline")
        daily_timeline = helper2.daily_timeline(selected_user, df)
        fig, ax = plt.subplots()
        ax.plot(daily_timeline['date'], daily_timeline['Message'],color = 'black')
        plt.xticks(rotation='vertical')
        st.pyplot(fig)

        #activity map
        st.title("Activity Map")
        col1, col2 = st.columns(2)

        with col1:
            st.header("Most Busy Day")
            busy_day = helper2.week_activity_map(selected_user,df)
            fig, ax = plt.subplots()
            ax.bar(busy_day['day_name'],busy_day['count'],color = 'green')
            plt.xticks(rotation = 'vertical')
            st.pyplot(fig)
        with col2:
            st.header("Most Busy Month")
            busy_month = helper2.month_activity_map(selected_user,df)
            fig, ax = plt.subplots()
            ax.bar(busy_month['month'],busy_month['count'],color = 'blue')
            plt.xticks(rotation = 'vertical')
            st.pyplot(fig)

        st.title("Weakly activity Map")
        activity_hmap = helper2.activity_heatmap(selected_user,df)
        fig, ax = plt.subplots()
        sns.heatmap(activity_hmap,ax = ax)
        st.pyplot(fig)

        # finding the busiest user to the End

        if selected_user == 'Overall':
            st.title('Most Busy User')
            x,new_df = helper2.most_busy_users(df)
            fig, ax = plt.subplots()
            col1, col2 = st.columns(2)

            with col1:
                ax.bar(x.index, x.values,color = 'Red')
                plt.xticks(rotation='vertical')
                st.pyplot(fig)

            with col2:
                st.dataframe(new_df)

        # wordcloud
        st.title("Wordcloud")
        df_wc = helper2.create_wordcloud(selected_user,df)
        fig,ax = plt.subplots()
        ax.imshow(df_wc)
        st.pyplot(fig)

        #Most common word
        most_common_df = helper2.most_common_words(selected_user,df)
        st.title("Most Commmon Used Wards")
        fig,ax = plt.subplots()
        ax.barh(most_common_df['Word'],most_common_df['Count'])
        plt.xticks(rotation = 'vertical')
        st.pyplot(fig)

        #emoji df
        emoji_df = helper2.emoji_helper(selected_user,df)
        st.title("Emoji Analysis")
        col1, col2 = st.columns(2)
        with col1:
          st.dataframe(emoji_df)

        with col2:
            fig, ax = plt.subplots()

            # Use emojis directly as labels
            ax.pie(emoji_df['Count'], labels=emoji_df['emojis'])

            ax.axis('equal')  # Ensure the pie chart is circular
            st.pyplot(fig)