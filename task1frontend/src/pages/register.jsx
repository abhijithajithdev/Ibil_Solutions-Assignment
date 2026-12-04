import { useState } from "react";
import API from "../services/api";
import { Link } from "react-router-dom";


function Register() {
    const [errors, setErrors] = useState({});
    const getErrorMessage = (error) => {
    return Array.isArray(error) ? error[0] : error;
    };
    const [formData, setFormData] = useState({
        username: "",
        email: "",
        dob: "",
        password: "",
        confirm_password: "",
    });

    const validateField = (name, value) => {
    let message = "";
        if (name === "username") {
            if (!value) {
                message = "Username is required";
                }
                
            else if (value.length < 3) {
                message = "Username must be at least 3 characters";
            }

            else if (!/^[a-zA-Z][a-zA-Z0-9]*$/.test(value)) {
                message = "Username must start with a letter and contain only letters and numbers";
            }
        }

        else if (name === "email") {
        if (!value) {
            message = "Email is required";
                }
        else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value)) {
            message = "Enter a valid email address";
                }
            }

        else if (name === "password") {
            if (value.length < 8) {
            message = "Password must contain at least 8 characters";
                }
        else if (!/[!@#%^&*()_+]/.test(value)) {
            message = "Password must contain a special character";
                }
            }
            
        else if (name === "dob") {
            const today = new Date();
            const birthDate = new Date(value);
            if (birthDate > today) {
                message = "Date of birth cannot be in the future";
            }
        }

        else if (name === "confirm_password") {
            if (value !== formData.password) {
            message = "Passwords do not match";
                }
            }
        return message;
    };


        const handleChange = (e) => {
            const { name, value } = e.target;
            setFormData({
            ...formData,
            [name]: value
            });
            const errorMessage = validateField(name, value);
            if (name === "password" && formData.confirm_password) {
            setErrors(prev => ({
                    ...prev,
                    password: errorMessage,
                    confirm_password:
                    value !== formData.confirm_password
                    ? "Passwords do not match"
                    : ""
            }));

            return;
            }
            setErrors({
                ...errors,
                [name]: errorMessage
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
            if (error.response?.data) {
                setErrors(error.response.data);
            }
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
            />
            {errors.username && (
                <p className="error">{getErrorMessage(errors.username)}</p>
                )}
            
            <input
                type="email"
                name="email"
                placeholder="Email"
                value={formData.email}
                onChange={handleChange}
            />
            {errors.email && (
                <p className="error">{getErrorMessage(errors.email)}</p>
            )}

             <input
                type="date"
                name="dob"
                placeholder="Date of Birth"
                value={formData.dob}
                onChange={handleChange}
            />
            {errors.dob && (
                <p className="error">{getErrorMessage(errors.dob)}</p>
            )}

            <input
                type="password"
                name="password"
                placeholder="Password"
                value={formData.password}
                onChange={handleChange}
            />
            {errors.password && (
                <p className="error">{getErrorMessage(errors.password)}</p>
            )}

            <input
                type="password"
                name="confirm_password"
                placeholder="Confirm Password"
                value={formData.confirm_password}
                onChange={handleChange}
            />
            {errors.confirm_password && (
                <p className="error">{getErrorMessage(errors.confirm_password)}</p>
            )}

            <input
                type="file"
                name="profile_picture"
                accept="image/*"
                onChange={(e) => setProfilePicture(e.target.files[0])}
            />
            {errors.profile_picture && (
                <p className="error">{getErrorMessage(errors.profile_picture)}</p>
            )}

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