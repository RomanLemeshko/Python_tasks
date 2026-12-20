from typing import Protocol

class Notifier(Protocol):
    def send(self, user_id: int, text: str) -> None:
        ...

class EmailNotifier:
    def send(self, user_id: int, text: str) -> None:
        print(f"Email {user_id}, message: {text}")

class TelegramNotifier:
    def send(self, user_id: int, text: str) -> None:
        print(f"Telegram {user_id}, message: {text}")



def notify_all(notifiers: list[Notifier], user_id: int, text: str) -> None:
    for notifier in notifiers:
        notifier.send(user_id, text)

notify_all([EmailNotifier(), TelegramNotifier()], 1, "Hi")


class SmsNotifier:
    def send(self, user_id: int, text: str) -> None:
        print(f"Sms {user_id}, message: {text}")

notify_all([EmailNotifier(), TelegramNotifier(), SmsNotifier()], 1, "Hello")