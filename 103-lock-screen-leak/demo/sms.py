"""The clinic's SMS gateway client. Tests replace it with a fake."""


class SmsGateway:
    def send(self, phone: str, text: str) -> None:
        raise NotImplementedError("needs the gateway's API key")
