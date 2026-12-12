import { useLocation, useNavigate } from "react-router-dom";
import API from "../services/api";

function Dashboard() {
    const location = useLocation();
    const navigate = useNavigate();

    const username = location.state?.username;
    const profilePicture = location.state?.profilePicture;

    const handleLogout = async () => {
        try {
            const refreshToken = localStorage.getItem("refresh");

            // Send refresh token to Django
            await API.post("logout/", {
                refresh: refreshToken
            });

        } catch (error) {
            console.log("Logout error:", error.response?.data);

        } finally {
            // Clear tokens from browser
            localStorage.removeItem("access");
            localStorage.removeItem("refresh");

            // Navigate to login
            navigate("/login", { replace: true });
        }
    };

    return (
        <div className="dashboard">
            <div className="profile-section">
                <div className="dashboarddiv">

                    <h2>Welcome, {username}!</h2><br></br>

                    <p>
                        Good to see you again. <br />
                        Congratulations<br />
                        Have a great day! <br /><br />
                    </p>

                    <button onClick={handleLogout}>
                        Logout
                    </button><br /><br />
                    <button onClick={() => navigate("/profile1", { state: { username, profilePicture } })}>
                        View Profile
                    </button>
                </div>
            </div>
        </div>
    );
}

export default Dashboard;