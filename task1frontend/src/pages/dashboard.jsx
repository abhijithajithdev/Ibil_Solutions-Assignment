import { useLocation } from "react-router-dom";
import { useNavigate } from "react-router-dom";

function Dashboard() {
    const location = useLocation();
    const username = location.state?.username;
    const profilePicture = location.state?.profilePicture;
    const navigate = useNavigate();
    return (
        <div className="dashboard">
            <div className="profile-section">
                <div className="dashboarddiv">
                    <h2>Welcome, {username}!</h2><br></br>
                    <p>Good to see you again.  <br />
                        Congratulations<br /> 
                        Have a great day! <br /><br />
                    </p>
                    <button onClick={() => {
                        navigate("/login", { replace: true });
                    } }>
                        Logout
                    </button>
                </div>
                {profilePicture && (
                    <img
                        src={profilePicture}
                        alt="Profile"
                        className="profile-picture"
                    />
                )}
                
            </div>
        </div>
    );
}

export default Dashboard;