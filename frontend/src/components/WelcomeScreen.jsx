import React from 'react';
import '../styles/components.css';

/**
 * WelcomeScreen Component
 * Initial welcome screen with quick action buttons
 */
const WelcomeScreen = ({ onQuickAction }) => {
  const quickActions = [
    "What is Z-score?",
    "How do I apply for university?",
    "Tell me about Mahapola scholarship",
    "Check eligibility for Computer Science"
  ];

  return (
    <div className="welcome-screen">
      <h1 className="welcome-title">Welcome to EduGuide AI</h1>
      <p className="welcome-subtitle">
        Your intelligent assistant for transitioning from A/L to university in Sri Lanka.
        Ask me anything about admissions, eligibility, courses, scholarships, and more!
      </p>
      <div className="quick-actions">
        {quickActions.map((action, index) => (
          <button
            key={index}
            className="quick-action-button"
            onClick={() => onQuickAction(action)}
          >
            {action}
          </button>
        ))}
      </div>
    </div>
  );
};

export default WelcomeScreen;

