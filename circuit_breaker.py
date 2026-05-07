"""Provide a simple circuit breaker for protecting agent calls."""


class CircuitBreaker:
    """Stop calling an agent after repeated failures."""

    def __init__(self, agent_name: str, max_failures: int = 3) -> None:
        """Store the protected agent name and initialize breaker state."""
        self.agent_name = agent_name  # Keep the readable name of the agent this breaker protects.
        self.max_failures = max_failures  # Store how many failures are allowed before the circuit opens.
        self.failure_count = 0  # Start with zero recorded failures because no calls have happened yet.
        self.is_open = False  # Start closed so calls are allowed until failures reach the limit.
        self.last_error = ""  # Start with no saved error message because nothing has failed yet.

    def call(self, func, *args, **kwargs):
        """Run a function only while the circuit is closed."""
        if self.is_open:  # Skip work immediately when the circuit is already open.
            print(f"Circuit breaker OPEN for {self.agent_name} - skipping")  # Tell the user the agent call was blocked.
            return None  # Return None because the protected function was not executed.

        try:  # Try to run the protected function normally.
            result = func(*args, **kwargs)  # Pass through every positional and keyword argument to the function.
            self.failure_count = 0  # Reset the failure streak after any successful call.
            return result  # Return the successful function result to the caller.
        except Exception as error:  # Catch any exception so one bad agent does not crash the whole system.
            self.failure_count += 1  # Count this failed attempt toward the breaker limit.
            self.last_error = str(error)  # Save the latest error message for status reporting.
            print(f"Agent {self.agent_name} failed: {error}")  # Report the failure without raising it further.

            if self.failure_count >= self.max_failures:  # Open the circuit once the failure limit has been reached.
                self.is_open = True  # Mark the circuit as open so future calls will be skipped.
                print(  # Explain exactly why the breaker changed state.
                    f"Circuit breaker OPENED for {self.agent_name} after {self.max_failures} failures"
                )

            return None  # Return None because the protected function failed.

    def reset(self) -> None:
        """Close the circuit and clear saved failure information."""
        self.failure_count = 0  # Clear the failure streak so the agent can try again.
        self.is_open = False  # Close the circuit so future calls are allowed.
        self.last_error = ""  # Clear the saved error because the breaker has been reset.
        print(f"Circuit breaker reset for {self.agent_name}")  # Confirm the reset happened.

    def status(self) -> None:
        """Print the current circuit breaker state."""
        status_text = "OPEN" if self.is_open else "HEALTHY"  # Translate the boolean state into readable status text.
        last_error_text = self.last_error if self.last_error else "none"  # Show "none" when no error has been saved.

        print(f"Agent: {self.agent_name}")  # Print which agent this status belongs to.
        print(f"Status: {status_text}")  # Print whether the breaker is healthy or open.
        print(f"Failures: {self.failure_count}/{self.max_failures}")  # Print current failures against the limit.
        print(f"Last error: {last_error_text}")  # Print the last saved error message.


if __name__ == "__main__":  # Run the demo only when this file is executed directly.
    breaker = CircuitBreaker("test_agent")  # Create a breaker that protects a demo agent named test_agent.

    def failing_agent() -> None:  # Define a sample agent function that always fails.
        raise RuntimeError("deliberate test error")  # Raise an error on purpose to test the breaker.

    for attempt in range(4):  # Try four calls so the fourth call proves the circuit is already open.
        print(f"Attempt {attempt + 1}")  # Show which demo attempt is about to run.
        breaker.call(failing_agent)  # Run the failing function through the circuit breaker.

    breaker.status()  # Print the final breaker state after the demo attempts.
