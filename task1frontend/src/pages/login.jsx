import { useState } from "react";
import API from "../services/api";
import { Link, useNavigate } from "react-router-dom";

function Login() {
    const [formData, setFormData] = useState({
        username: "",
        password: ""
    });
    const navigate = useNavigate();
    const handleChange = (e) => {
        setFormData({
            ...formData,
            [e.target.name]: e.target.value
        });
    };
    
    const handleSubmit = async (e) => {
        e.preventDefault();
        try {
            const response = await API.post("login/", formData);
            // Save JWT tokens
            localStorage.setItem("access", response.data.access);
            localStorage.setItem("refresh", response.data.refresh);
            
            // Navigate to dashboard
            navigate("/dashboard", {
            state: {
                username: formData.username,
                profilePicture: response.data.profile_picture
                }
                });
        } catch (error) {
            console.log(error.response?.data);
            alert("Invalid username or password!");
        }
    };

    return (
        <div id="center">
            <form onSubmit={handleSubmit} className="loginform">
                <h2>Login</h2>
                <input
                    type="text"
                    name="username"
                    placeholder="Username"
                    value={formData.username}
                    onChange={handleChange}
                    required
                />
                <input
                    type="password"
                    name="password"
                    placeholder="Password"
                    value={formData.password}
                    onChange={handleChange}
                    required
                />
                <button type="submit">Login</button>
                <p>
                    Don't have an account? <Link to="/">Register</Link>
                </p>
            </form>
        </div>
    );
}
export default Login;


