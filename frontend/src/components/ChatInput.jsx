function ChatInput({
  question,
  setQuestion,
  sendMessage
}) {
  return (
    <div className="chat-input">

      <input
        type="text"
        placeholder="Ask a medical question..."
        value={question}
        onChange={(e) =>
          setQuestion(e.target.value)
        }
      />

      <button onClick={sendMessage}>
        Send
      </button>

    </div>
  );
}

export default ChatInput;