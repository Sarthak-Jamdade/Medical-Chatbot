import ReactMarkdown from "react-markdown";

function ChatMessage({ sender, text }) {
  return (
    <div
      className={
        sender === "user"
          ? "user-message"
          : "bot-message"
      }
    >
      <ReactMarkdown>{text}</ReactMarkdown>
    </div>
  );
}

export default ChatMessage;