import React, { useState, useRef, useEffect } from 'react';
import '../styles/components.css';

/**
 * InputBar Component
 * Message input field with send button
 */
const InputBar = ({ onSendMessage, isLoading, disabled }) => {
  const [message, setMessage] = useState('');
  const inputRef = useRef(null);

  useEffect(() => {
    // Focus input on mount
    inputRef.current?.focus();
  }, []);

  const handleSubmit = (e) => {
    e.preventDefault();
    if (message.trim() && !isLoading && !disabled) {
      onSendMessage(message.trim());
      setMessage('');
      inputRef.current?.focus();
    }
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSubmit(e);
    }
  };

  return (
    <form className="input-bar" onSubmit={handleSubmit}>
      <input
        ref={inputRef}
        type="text"
        className="input-field"
        placeholder="Ask me anything about university admissions..."
        value={message}
        onChange={(e) => setMessage(e.target.value)}
        onKeyPress={handleKeyPress}
        disabled={isLoading || disabled}
      />
      <button
        type="submit"
        className="send-button"
        disabled={!message.trim() || isLoading || disabled}
        aria-label="Send message"
      >
        →
      </button>
    </form>
  );
};

export default InputBar;

