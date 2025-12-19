import React from 'react';
import '../styles/components.css';

/**
 * TypingIndicator Component
 * Shows animated typing indicator when AI is thinking
 */
const TypingIndicator = () => {
  return (
    <div className="typing-indicator">
      <div className="typing-dot"></div>
      <div className="typing-dot"></div>
      <div className="typing-dot"></div>
    </div>
  );
};

export default TypingIndicator;

