import { useState } from "react";
import Header from "./components/Header";
import ChatInput from "./components/ChatInput";
import "./App.css";
import axios from "axios"
import ReactMarkdown from "react-markdown";

function App() {

  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState([
    {
      sender: "bot",
      text: "Hello, How Can I Help You...."
    }
  ]);


  const sendMessage = async () => {

    if (!question.trim()) return;
    const userQuestion = question;

    setMessages((prev) => [
      ...prev,
      {
        sender: "user",
        text: userQuestion
      }
    ]);

    setQuestion("");
    try {

      const response = await axios.post(
        "http://127.0.0.1:8000/chat",
        {
          question: userQuestion,
          history: messages
        }
      );

      setMessages((prev) => [
        ...prev,
        {
          sender: "bot",
          text: response.data.answer
        }
      ]);

    } catch (error) {

      setMessages((prev) => [
        ...prev,
        {
          sender: "bot",
          text: "Sorry, something went wrong."
        }
      ]);

      console.error(error);
    }
  };
  return (
    <div className="chat-container">
      <Header />

      <div className="chat-messages">

        {messages.map((message, index) => (
          <div
            key={index}
            className={
              message.sender === "user"
                ? "user-message"
                : "bot-message"
            }
          >
            <ReactMarkdown>
              {message.text}
            </ReactMarkdown>
          </div>
        ))}

      </div>

      <ChatInput
        question={question}
        setQuestion={setQuestion}
        sendMessage={sendMessage}
      />
    </div>
  );
}

export default App;