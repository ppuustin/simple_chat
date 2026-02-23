import time, datetime

import streamlit as st
from llm_provider import GptProvider

client = GptProvider()

st.set_page_config(page_title='Simple Chat App', page_icon='💬')                 # setup page
st.title('💬 Simple Streamlit Chat App')

if 'messages' not in st.session_state:                                           # init chat history
    st.session_state.messages = []

for msg in st.session_state.messages:                                            # display past messages
    with st.chat_message(msg['role']):
        st.write(msg['content'])
        #st.markdown(message['content'])

def append_to_hist(role, content):
    st.session_state.messages.append({'role': role, 'content': content})

def response_generator(prompt):
    response = f'You said: **{prompt}**'
    for word in response.split():
        yield word + " "
        time.sleep(0.05)

#age = st.slider("Choose...", 0, 1, 1)

with st.container(horizontal = True):
    _from = datetime.date.today()
    _to = _from + datetime.timedelta(days=1)
    _from = st.date_input('Start date', _from)
    _to = st.date_input('End date', _to)

if _from < _to:
    st.success('Start date: {0}\n\nEnd date: {0}'.format(_from, _to))
else:
    st.error('Error: End date must be after start date.')

# -----------------------------------------------------------

if prompt := st.chat_input('Type your message...') :                             # prompt
    
    with st.chat_message('user'):                                                # display prompt
        st.write(prompt)
        #st.markdown(prompt)

    append_to_hist('user', prompt)                                               # prompt to history

    with st.chat_message('assistant'):                                           # display response
        #response = response_generator(prompt):                                  
        #st.write(response)
        response = st.write_stream(client.prompt(st.session_state.messages))

    append_to_hist('assistant', response)                                        # response to history

