import React, { useState, useEffect, useRef } from 'react';
import ChatMessage from './ChatMessage';
import ChatInput from './ChatInput';
import { sendChatMessage } from '../services/api';
import './ChatContainer.css';

/**
 * ChatContainer Component
 * Main container for the chat interface
 */
const ChatContainer = () => {
    const [messages, setMessages] = useState([]);
    const [isLoading, setIsLoading] = useState(false);
    const [sessionId] = useState(() => `session-${Date.now()}`);
    const messagesEndRef = useRef(null);
    const messagesContainerRef = useRef(null);

    // Auto-scroll to bottom when new messages arrive
    const scrollToBottom = () => {
        messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
    };

    useEffect(() => {
        scrollToBottom();
    }, [messages]);

    // Show welcome message on first load
    useEffect(() => {
        const welcomeMessage = {
            id: 'welcome',
            message: 'Halo! Saya adalah Football AI Assistant. Tanyakan apa saja tentang sepak bola Eropa, mulai dari statistik pemain, hasil pertandingan, hingga berita terbaru! ⚽',
            isUser: false,
            timestamp: new Date(),
            sources: [],
        };
        setMessages([welcomeMessage]);
    }, []);

    const handleSendMessage = async (messageText) => {
        // Add user message to chat
        const userMessage = {
            id: `user-${Date.now()}`,
            message: messageText,
            isUser: true,
            timestamp: new Date(),
        };
        setMessages((prev) => [...prev, userMessage]);
        setIsLoading(true);

        try {
            // Send message to API
            const response = await sendChatMessage(messageText, sessionId);

            // Add AI response to chat
            const aiMessage = {
                id: `ai-${Date.now()}`,
                message: response.response || response.message,
                isUser: false,
                timestamp: new Date(),
                sources: response.sources || [],
            };
            setMessages((prev) => [...prev, aiMessage]);
        } catch (error) {
            // Show error message
            const errorMessage = {
                id: `error-${Date.now()}`,
                message: `Maaf, terjadi kesalahan: ${error.message}. Pastikan backend sudah berjalan di http://localhost:8000`,
                isUser: false,
                timestamp: new Date(),
                sources: [],
            };
            setMessages((prev) => [...prev, errorMessage]);
        } finally {
            setIsLoading(false);
        }
    };

    const handleClearChat = () => {
        if (window.confirm('Apakah Anda yakin ingin menghapus riwayat chat?')) {
            setMessages([]);
            // Re-add welcome message
            const welcomeMessage = {
                id: 'welcome-new',
                message: 'Chat telah dibersihkan. Silakan mulai percakapan baru! ⚽',
                isUser: false,
                timestamp: new Date(),
                sources: [],
            };
            setMessages([welcomeMessage]);
        }
    };

    return (
        <div className="chat-container">
            {/* Chat Header */}
            <div className="chat-header glass-effect">
                <div className="chat-info">
                    <span className="chat-session-id">Session: {sessionId.slice(-8)}</span>
                    <span className="chat-message-count">{messages.length} pesan</span>
                </div>
                <button className="clear-chat-btn" onClick={handleClearChat} title="Hapus chat">
                    🗑️ Hapus Chat
                </button>
            </div>

            {/* Messages Area */}
            <div className="messages-container" ref={messagesContainerRef}>
                <div className="messages-wrapper">
                    {messages.length === 0 ? (
                        <div className="empty-state">
                            <div className="empty-icon">⚽</div>
                            <h3>Mulai Percakapan</h3>
                            <p>Tanyakan apa saja tentang sepak bola Eropa!</p>
                        </div>
                    ) : (
                        messages.map((msg) => (
                            <ChatMessage
                                key={msg.id}
                                message={msg.message}
                                isUser={msg.isUser}
                                timestamp={msg.timestamp}
                                sources={msg.sources}
                            />
                        ))
                    )}

                    {/* Loading indicator */}
                    {isLoading && (
                        <div className="typing-indicator">
                            <div className="typing-dots">
                                <span></span>
                                <span></span>
                                <span></span>
                            </div>
                            <span className="typing-text">AI sedang mengetik...</span>
                        </div>
                    )}

                    <div ref={messagesEndRef} />
                </div>
            </div>

            {/* Input Area */}
            <ChatInput onSendMessage={handleSendMessage} disabled={isLoading} />
        </div>
    );
};

export default ChatContainer;
