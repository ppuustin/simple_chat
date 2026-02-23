import os

#0. Install Azure cli + az login (Microsoft SDKs\Azure\CLI2\wbin)
#1. Azure OpenAI
#2. Create + Deploy
#3. Resource mgmt: Keys and Endpoint

class GptProvider():
    def __init__(self):
        self.client = self.create_gpt_client()
        self.model = os.getenv('AZURE_OPENAI_DEPLOYMENT')
        self.max_tokens = os.getenv('MAX_TOKENS', 300)
        self.temperature = os.getenv('TEMPERATURE', 0.0)

    def create_gpt_client(self):
        from openai import AzureOpenAI
        client = AzureOpenAI(
            azure_endpoint = os.getenv('AZURE_OPENAI_ENDPOINT'),
            api_key = os.getenv('AZURE_OPENAI_API_KEY'),
            api_version = os.getenv('AZURE_OPENAI_VERSION')
        )
        return client

    def prompt(self, messages):        
        stream = self.client.chat.completions.create(
            model = self.model,
            messages = [
                {'role': m['role'], 'content': m['content']}
                for m in messages
            ],
            temperature = self.temperature,
            max_tokens = self.max_tokens,
            stream = True,
            #top_p=0.95,
            #frequency_penalty=0,
            #presence_penalty=0,
            #stop=None,
        )
        for event in stream:
            print(event)
            yield event
            
    def get_prompt(user_query, context):
        instruction = '''Your job is to answer the user's question from the provided context. Follow the following instructions:
                    1. Don't use anything outside of the context and only use provided context.
                    2. Provide the reference page number where you found the answer.
                    3. When using the context, add also the reference in brackets, for example [info1.pdf]. Do not combine the references, list them separately for example [info1.pdf][info2.pdf].
                    4. If you don't find the answer, return only 'The answer not found.' as an only answer.
                 '''
        
        prompt = f'''
            <instruction>{instruction}</instruction>,
            <user_query>{user_query}</user_query>,
            <context>{context}</context>'''
  
        return prompt

class EmbeddingProvider():
    def __init__(self):
        self.client = self.create_gpt_client()
        self.model = os.getenv('AZURE_EMBEDDING_DEPLOYMENT')

    def create_gpt_client(self):
        from openai import AzureOpenAI
        client = AzureOpenAI(
            azure_endpoint = os.getenv('AZURE_OPENAI_ENDPOINT'),
            api_key = os.getenv('AZURE_OPENAI_API_KEY'),
            api_version = os.getenv('AZURE_EMBEDDING_VERSION')
        )
        return client

    def get_embeddings(self, chunk):
        from tenacity import retry, stop_after_attempt, wait_random_exponential

        def before_retry_sleep(retry_state):
            print(f'Rate limited on the OpenAI API, sleeping before retrying...')

        @retry(wait=wait_random_exponential(min=1, max=30), stop=stop_after_attempt(2), before_sleep=before_retry_sleep)
        def generate_embeddings(text, model):
            return self.client.embeddings.create(input=[text], model=model).data[0].embedding

        return generate_embeddings(chunk, self.model)
