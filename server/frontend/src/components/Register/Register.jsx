
import React, { useState } from 'react';
import "./Register.css";
import Header from '../Header/Header';

const Register = () => {
    const [userName, setUserName] = useState("");
    const [firstName, setFirstName] = useState("");
    const [lastName, setLastName] = useState("");
    const [email, setEmail] = useState("");
    const [password, setPassword] = useState("");
    const [message, setMessage] = useState("");
    const [loading, setLoading] = useState(false);

    const handleRegister = async (e) => {
        e.preventDefault();
        setMessage("");
        setLoading(true);

        try {
            const response = await fetch("/djangoapp/register", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    userName,
                    firstName,
                    lastName,
                    email,
                    password
                })
            });

            const data = await response.json();

            if (response.ok) {
                setMessage("Registration successful! You can now log in.");
                setUserName("");
                setFirstName("");
                setLastName("");
                setEmail("");
                setPassword("");
            } else {
                setMessage(data.message || "Registration failed.");
            }
        } catch (error) {
            console.error("Registration error:", error);
            setMessage("Unable to connect to the server. Please try again.");
        } finally {
            setLoading(false);
        }
    };

    return (
        <div>
            <Header />

            <form className="register_container" onSubmit={handleRegister}>
                <h1 className="header">Register</h1>

                <div className="inputs">
                    <div className="input">
                        <input className="input_field" type="text"
                            placeholder="Username" value={userName}
                            onChange={(e) => setUserName(e.target.value)} required />
                    </div>

                    <div className="input">
                        <input className="input_field" type="text"
                            placeholder="First Name" value={firstName}
                            onChange={(e) => setFirstName(e.target.value)} required />
                    </div>

                    <div className="input">
                        <input className="input_field" type="text"
                            placeholder="Last Name" value={lastName}
                            onChange={(e) => setLastName(e.target.value)} required />
                    </div>

                    <div className="input">
                        <input className="input_field" type="email"
                            placeholder="Email" value={email}
                            onChange={(e) => setEmail(e.target.value)} required />
                    </div>

                    <div className="input">
                        <input className="input_field" type="password"
                            placeholder="Password" value={password}
                            onChange={(e) => setPassword(e.target.value)} required />
                    </div>
                </div>

                {message && <p>{message}</p>}

                <div className="submit_panel">
                    <button className="submit" type="submit" disabled={loading}>
                        {loading ? "Registering..." : "Register"}
                    </button>
                </div>
            </form>
        </div>
    );
};

export default Register;

