class ResponseService:
    def __init__(self, response: dict) -> None:
        self.__response: dict = response

    def normalize(self):

        if len(self.__response['results']) > 0:
            return self.__response['results'][0]
        return self.__response['results']

    def verify_content(self):
        contents: list[str] = []

        if isinstance(self.__response['results'], dict):
            return self.__response['results'][0]['content']
        elif isinstance(self.__response['results'], list):
            for result in self.__response['results']:
                contents.append(result['content'])
            return contents
        raise TypeError("Tipo errado")

    def get_query(self):
        if 'query' not in self.__response:
            raise KeyError("Chave 'query' não encontrada.")
        return self.__response['query']

    def get_keys(self):
        keys: list[str] = ['query', 'follow_up_questions', 'answer', 'images', 'results', 'response_time', 'request_id']
        if self.__response.keys() == keys:
            raise KeyError(f"O response não trouxe as chaves do objeto. {self.__response}")
        return self.__response.keys()

    def get_values(self):
        if not self.__response.values():
            raise ValueError(f"O response não trouxe valores no objeto. {self.__response}")
        return self.__response.values()

    def get_content(self):
        return self.normalize()

    def get_context_score(self):

        context: dict = self.normalize()
        if 'score' not in context:
            raise ValueError("O context veio vázio")
        return context['score']

    def get_content_raw(self):

        content: dict = self.normalize()
        if 'raw_content' not in content:
            raise KeyError("A chave raw_content não veio.")
        return content['raw_content']

    def get_content_id(self):

        content: dict = self.normalize()
        if 'id' not in content:
            raise KeyError("A chave id não veio.")
        return content['id']

    def get_response(self):
        return self.__response

    def get_response_time(self):
        if 'response_time' not in self.__response:
            raise KeyError("A chave response_time não veio.")
        return self.__response['response_time']

    def get_request_id(self):
        if 'request_id' not in self.__response:
            raise KeyError("A chave id não veio.")
        return self.__response['request_id']
