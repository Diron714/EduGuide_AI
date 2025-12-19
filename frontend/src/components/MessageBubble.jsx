import React from 'react';
import '../styles/components.css';

/**
 * MessageBubble Component
 * Displays individual chat messages
 */
const MessageBubble = ({ message }) => {
  const formatTime = (timestamp) => {
    if (!timestamp) return '';
    const date = new Date(timestamp);
    return date.toLocaleTimeString('en-US', { 
      hour: '2-digit', 
      minute: '2-digit' 
    });
  };

  return (
    <div className={`message-bubble ${message.sender}`}>
      <div className="message-text">
        {message.text.split('\n').map((line, index) => (
          <React.Fragment key={index}>
            {line}
            {index < message.text.split('\n').length - 1 && <br />}
          </React.Fragment>
        ))}
      </div>
      {message.timestamp && (
        <div className="message-time">
          {formatTime(message.timestamp)}
        </div>
      )}
    </div>
  );
};

export default MessageBubble;

