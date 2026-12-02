import { useState } from "react";
import API from "../services/api";
import { Link } from "react-router-dom";

function Register() {
    
    const [formData, setFormData] = useState({
        username: "",
        email: "",
        dob: "",
        password: "",
        confirm_password: "",
    });

    const handleChange = (e) => {
        setFormData({
            ...formData,
            [e.target.name]: e.target.value
        });
    };

const handleSubmit = async (e) => {
    e.preventDefault();
    try {
        const data = new FormData();
        data.append("username", formData.username);
        data.append("email", formData.email);
        data.append("password", formData.password);
        data.append("confirm_password", formData.confirm_password);
        data.append("dob", formData.dob);
        if (profilePicture) {
            data.append("profile_picture", profilePicture);
        }
        const response = await API.post("register/", data);
        alert("Registration successful!");
        console.log(response.data);
    } catch (error) {
        console.log(error.response?.data);
        alert("Registration failed!");
    }
};
    const [profilePicture, setProfilePicture] = useState(null);
    return (
    <div id="center">
        <form onSubmit={handleSubmit} className="loginform">
            <h2>Create Account</h2>
            <input
                type="text"
                name="username"
                placeholder="Username"
                value={formData.username}
                onChange={handleChange}
                required
            />

            <input
                type="email"
                name="email"
                placeholder="Email"
                value={formData.email}
                onChange={handleChange}
                required
            />

             <input
                type="date"
                name="dob"
                placeholder="Date of Birth"
                value={formData.dob}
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

            <input
                type="password"
                name="confirm_password"
                placeholder="Confirm Password"
                value={formData.confirm_password}
                onChange={handleChange}
                required
            />
            <input
                type="file"
                name="profile_picture"
                accept="image/*"
                onChange={(e) => setProfilePicture(e.target.files[0])}
            />

            <button type="submit">Register</button>
            <p>
                Already have an account?
                <Link to="/login"> Login</Link>
            </p>
        </form>
    </div>
);
}

export default Register;