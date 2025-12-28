import imaplib
import email
from email.header import decode_header
import os

class GmailClient:
    def __init__(self, user, password):
        self.user = user
        self.password = password
        self.mail = None

    def connect(self):
        self.mail = imaplib.IMAP4_SSL("imap.gmail.com")
        self.mail.login(self.user, self.password)
        self.mail.select("inbox")

    def search_emails(self, query):
        status, messages = self.mail.search(None, query)
        if status != "OK":
            return []
        return messages[0].split()

    def fetch_attachment(self, msg_id, download_dir="."):
        status, msg_data = self.mail.fetch(msg_id, "(RFC822)")
        if status != "OK":
            return None

        for response_part in msg_data:
            if isinstance(response_part, tuple):
                msg = email.message_from_bytes(response_part[1])
                for part in msg.walk():
                    if part.get_content_maintype() == "multipart":
                        continue
                    if part.get("Content-Disposition") is None:
                        continue
                    
                    filename = part.get_filename()
                    if filename:
                        filename = self._decode_header(filename)
                        if filename.endswith(".pdf"):
                            filepath = os.path.join(download_dir, filename)
                            with open(filepath, "wb") as f:
                                f.write(part.get_payload(decode=True))
                            return filepath
        return None

    def _decode_header(self, header):
        decoded_header = decode_header(header)
        header_text = ""
        for text, encoding in decoded_header:
            if isinstance(text, bytes):
                header_text += text.decode(encoding if encoding else "utf-8")
            else:
                header_text += text
        return header_text

    def logout(self):
        if self.mail:
            self.mail.close()
            self.mail.logout()
