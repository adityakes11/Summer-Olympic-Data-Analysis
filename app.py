import streamlit as st
import pandas as pd
import preprocessor,helper
from helper import medal_tally
import plotly.express as px
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.figure_factory as ff

df=pd.read_csv('athlete_events.csv')
region_df=pd.read_csv('noc_regions.csv')

df= preprocessor.preprocess(df,region_df)

st.sidebar.title('Olympics Analysis Web App')
st.sidebar.image('https://logos-world.net/wp-content/uploads/2021/09/Olympics-Symbol.png')




user_menu=st.sidebar.radio('Select an Option',
                 ('Medal Tally','Overall Analysis','Country-wise Analysis','Athlete-wise Analysis')
)

if user_menu=='Medal Tally':
    st.sidebar.header('Medal Tally')
    years, country = helper.country_year_list(df)

    selected_year=st.sidebar.selectbox("Select Year",years)
    selected_country=st.sidebar.selectbox("Select Country",country)
    medal_tally =helper.fetch_medal_tally(df,selected_year,selected_country)
    if selected_country == 'Overall' and selected_year == 'Overall':
        st.title('Overall Tally')
    elif selected_country != 'Overall' and selected_year == 'Overall':
        st.title(selected_country + " Overall performance")
    elif selected_country == 'Overall' and selected_year != 'Overall':
        st.title('Medal Tally in ' + str(selected_year) + ' Olympics')
    elif selected_country != 'Overall' and selected_year != 'Overall':
        st.title(selected_country + " performance in " + str(selected_year) + " Olympics")
    st.table(medal_tally)

if user_menu=='Overall Analysis':
    editions= df['Year'].unique().shape[0]-1
    cities = df['City'].unique().shape[0]
    sports = df['Sport'].unique().shape[0]
    events = df['Event'].unique().shape[0]
    athletes = df['Name'].unique().shape[0]
    nations = df['region'].unique().shape[0]

    st.title('Top Statistics')

    col1, col2 ,col3= st.columns(3)
    with col1:
        st.header('Editions')
        st.title(editions)

    with col2:
        st.header('Hosts')
        st.title(cities)

    with col3:
        st.header('Sports')
        st.title(sports)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.header('Events')
        st.title(events)

    with col2:
        st.header('Nations')
        st.title(nations)

    with col3:
        st.header('Athletes')
        st.title(athletes)

    st.markdown("<br><br><br>", unsafe_allow_html=True)

    nations_over_time=helper.data_over_time(df,'region')
    fig = px.line(nations_over_time, x='Year', y='No of region')
    st.title('Participating Nations Over The Year')
    st.plotly_chart(fig)
    st.markdown("<br>", unsafe_allow_html=True)

    events_over_time = helper.data_over_time(df, 'Event')
    fig = px.line(events_over_time, x='Year', y='No of Event')
    st.title('Events Over  The Year')
    st.plotly_chart(fig)
    st.markdown("<br>", unsafe_allow_html=True)

    athletes_over_time = helper.data_over_time(df, 'Name')
    fig = px.line(athletes_over_time, x='Year', y='No of Name')
    st.title('Athletes Over  The Year')
    st.plotly_chart(fig)
    st.markdown("<br>", unsafe_allow_html=True)

    st.title('No of Events Over Time On The Basis Of Sport')
    fig,ax=plt.subplots(figsize=(20,20))
    x = df.drop_duplicates(['Year', 'Event', 'Sport'])
    ax=sns.heatmap(x.pivot_table(index='Sport', columns='Year', values='Event', aggfunc='count').fillna(0).astype('int'),annot=True)
    st.pyplot(fig)
    st.markdown("<br>", unsafe_allow_html=True)

    st.title('Most Successful Athletes')
    sport_list=df['Sport'].unique().tolist()
    sport_list.sort()
    sport_list.insert(0,'Overall')

    selected_sport= st.selectbox('Select a Sport',sport_list)
    x=helper.most_successful(df,selected_sport)
    st.table(x)

if user_menu=='Country-wise Analysis':

    st.sidebar.title('Country wise Analysis')

    country_list=df['region'].dropna().unique().tolist()
    country_list.sort()
    selected_country=st.sidebar.selectbox('Select a Country',country_list)


    country_df=helper.yearwise_medal_tally(df, selected_country)
    fig = px.line(country_df, x='Year', y='Medal')
    st.title(selected_country+' Medal Tally Over The Year')
    st.plotly_chart(fig)
    st.markdown("<br>", unsafe_allow_html=True)

    st.title(selected_country + ' excels in the following sports')
    pt=helper.country_event_heatmap(df, selected_country)
    fig, ax = plt.subplots(figsize=(20, 20))
    ax = sns.heatmap(pt,annot=True)
    st.pyplot(fig)
    st.markdown("<br>", unsafe_allow_html=True)

    st.title('Top 10 athletes of ' + selected_country)
    top10_df=helper.most_successful_countrywise(df, selected_country)
    st.table(top10_df)

if user_menu=='Athlete-wise Analysis':
    athlete_df = df.drop_duplicates(subset=['Name', 'region'])
    x1 = athlete_df['Age'].dropna()
    x2 = athlete_df[athlete_df['Medal'] == 'Gold']['Age'].dropna()
    x3 = athlete_df[athlete_df['Medal'] == 'Silver']['Age'].dropna()
    x4 = athlete_df[athlete_df['Medal'] == 'Bronze']['Age'].dropna()

    st.title('Distribution of Age of Athletes')
    fig = ff.create_distplot([x1, x2, x3, x4], ['Overall Age', 'Gold Medalist', 'Silver Medalist', 'Bronze Medalist'],show_hist=False, show_rug=False)
    fig.update_layout(autosize=False, width=1000, height=600)
    st.plotly_chart(fig)
    st.markdown("<br>", unsafe_allow_html=True)

    x = []
    name = []
    famous_sport = [
        'Basketball', 'Judo', 'Football', 'Tug-Of-War', 'Athletics', 'Swimming',
        'Badminton', 'Sailing', 'Gymnastics', 'Art Competitions', 'Handball',
        'Weightlifting', 'Wrestling', 'Water Polo', 'Hockey', 'Rowing', 'Fencing',
        'Shooting', 'Boxing', 'Taekwondo', 'Cycling', 'Diving', 'Canoeing', 'Tennis',
        'Golf', 'Softball', 'Archery', 'Volleyball', 'Synchronized Swimming',
        'Table Tennis', 'Baseball', 'Rhythmic Gymnastics', 'Rugby Sevens',
        'Beach Volleyball', 'Triathlon', 'Rugby', 'Polo', 'Ice Hockey'
    ]
    for sport in famous_sport:
        temp_df = athlete_df[athlete_df['Sport'] == sport]
        x.append(temp_df[temp_df['Medal'] == 'Gold']['Age'].dropna())
        name.append(sport)


    fig = ff.create_distplot(x, name, show_hist=False, show_rug=False)
    fig.update_layout(autosize=False, width=1000, height=600)
    st.title('Distribution of Age w.r.t Sports(Gold Medalist)')
    st.plotly_chart(fig)
    st.markdown("<br>", unsafe_allow_html=True)



    sport_list = df['Sport'].unique().tolist()
    sport_list.sort()
    sport_list.insert(0, 'Overall')

    st.title('Height vs Weight')
    selected_sport=st.selectbox('Select Sport',sport_list)
    temp_df=helper.weight_v_height(df, selected_sport)
    fig,ax=plt.subplots()
    ax=sns.scatterplot(x='Weight',y='Height',hue='Medal',style='Sex',data=temp_df,s=50)
    st.pyplot(fig)
    st.markdown("<br>", unsafe_allow_html=True)


    final=helper.men_vs_women(df)
    st.title('Men vs Women Participants Over Years')
    fig = px.line(final, x='Year', y=['Male', 'Female'])
    st.plotly_chart(fig)




