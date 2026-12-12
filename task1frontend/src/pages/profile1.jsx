import React from "react";

function Profile1() {
    const username = localStorage.getItem("username");
    const profilePicture = localStorage.getItem("profilePicture");

    return (
        <div style={{
            display: "flex",
            flexDirection: "column",
            alignItems: "center",
            justifyContent: "center",
            minHeight: "100vh",
            backgroundColor: "#ff0000"
        }}>

            <div style={{
                backgroundColor: "white",
                padding: "40px",
                borderRadius: "12px",
                textAlign: "center",
                boxShadow: "0 2px 10px rgba(0,0,0,0.1)"
            }}>

                <h2>My Profile</h2>

                <img
                    src={profilePicture || "https://via.placeholder.com/150"}
                    alt="Profile"
                    style={{
                        width: "150px",
                        height: "150px",
                        borderRadius: "50%",
                        objectFit: "cover",
                        border: "3px solid #ddd"
                    }}
                />

                <h3>{username || "User"}</h3>

            </div>
        </div>
    );
}

export default Profile1;