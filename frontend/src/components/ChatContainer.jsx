import React from 'react';
import MessageBubble from './MessageBubble';
import TypingIndicator from './TypingIndicator';
import InputBar from './InputBar';
import WelcomeScreen from './WelcomeScreen';
import '../styles/components.css';

/**
 * ChatContainer Component
 * Main chat interface container
 */
const ChatContainer = ({ messages, isLoading, onSendMessage, messagesEndRef }) => {
  const showWelcome = messages.length === 0;

  const handleQuickAction = (action) => {
    onSendMessage(action);
  };

  return (
    <div className="chat-container">
      <div className="chat-messages">
        {showWelcome ? (
          <WelcomeScreen onQuickAction={handleQuickAction} />
        ) : (
          <>
            {messages.map((message) => (
              <MessageBubble key={message.id} message={message} />
            ))}
            {isLoading && <TypingIndicator />}
            <div ref={messagesEndRef} />
          </>
        )}
      </div>
      <InputBar
        onSendMessage={onSendMessage}
        isLoading={isLoading}
        disabled={false}
      />
    </div>
  );
};

export default ChatContainer;

