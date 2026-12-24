
import { useState, useEffect, useRef } from "react";
import "./App.css";

function App() {
    const [question, setQuestion] = useState("");
    const [messages, setMessages] = useState([]);
    const [loading, setLoading] = useState(false);
    const [isOpen, setIsOpen] = useState(false);

    const chatBoxRef = useRef(null);

    useEffect(() => {
        if (isOpen) {
            chatBoxRef.current?.scrollTo({
                top: chatBoxRef.current.scrollHeight,
                behavior: "smooth"
            });
        }
    }, [messages, loading, isOpen]);

    async function sendMessage() {
        if (!question.trim() || loading) return;

        const userQuestion = question;

        setMessages(prev => [
            ...prev,
            { sender: "user", text: userQuestion }
        ]);

        setQuestion("");
        setLoading(true);

        try {
            const response = await fetch(
                "http://127.0.0.1:8000/api/chat/",
                {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({
                        question: userQuestion
                    })
                }
            );

            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.error || "Request failed");
            }

            setMessages(prev => [
                ...prev,
                { sender: "bot", text: data.answer }
            ]);

        } catch (error) {
            setMessages(prev => [
                ...prev,
                { sender: "bot", text: error.message }
            ]);
        } finally {
            setLoading(false);
        }
    }

    return (
        <>
            {isOpen && (
                <div className="chat-widget">
                    <div className="chat-header">
                        <div>
                            <h2>FAQ Assistant</h2>
                            <span>Ask us anything</span>
                        </div>

                        <button
                            className="close-btn"
                            onClick={() => setIsOpen(false)}
                        >
                            &times;
                        </button>
                    </div>

                    <div className="chat-box" ref={chatBoxRef}>
                        {messages.length === 0 && (
                            <div className="welcome-message">
                                <h3>Hello!</h3>
                                <p>How can I help you today?</p>
                            </div>
                        )}

                        {messages.map((message, index) => (
                            <div
                                key={index}
                                className={message.sender}
                            >
                                {message.text}
                            </div>
                        ))}

                        {loading && (
                            <div className="bot">
                                Bot is thinking...
                            </div>
                        )}
                    </div>

                    <div className="input-area">
                        <input
                            type="text"
                            value={question}
                            onChange={(e) => setQuestion(e.target.value)}
                            placeholder="Ask your question..."
                            onKeyDown={(e) => {
                                if (e.key === "Enter") sendMessage();
                            }}
                        />

                        <button
                            onClick={sendMessage}
                            disabled={loading || !question.trim()}
                        >
                            Send
                        </button>
                    </div>
                </div>
            )}

            <button
                className="chat-toggle"
                onClick={() => setIsOpen(prev => !prev)}
                aria-label={isOpen ? "Close chat" : "Open chat"}
            >
                {isOpen ? "×" : "☰"}
            </button>
        </>
    );
}

export default App;
