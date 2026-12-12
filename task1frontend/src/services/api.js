
import axios from "axios";

const API = axios.create({
    baseURL: "http://127.0.0.1:8000/api/",
});


API.interceptors.request.use(
    (config) => {
        const publicURLs = [
            "register/",
            "login/",
            "refresh-token/",
            "logout/"
        ];
        const isPublicAPI = publicURLs.some(url =>
            config.url?.includes(url)
        );
        if (!isPublicAPI) {
            const accessToken = localStorage.getItem("access");
            if (accessToken) {
                config.headers.Authorization = `Bearer ${accessToken}`;
            }
        }
        return config;
    },
    (error) => {
        return Promise.reject(error);
    }
);

// RESPONSE INTERCEPTOR
API.interceptors.response.use(
    (response) => {
        return response;
    },
    async (error) => {
        const originalRequest = error.config;
        if (
            error.response?.status === 401 &&
            !originalRequest._retry
        ) {
            originalRequest._retry = true;
            try {
                const refreshToken = localStorage.getItem("refresh");
                const response = await axios.post(
                    "http://127.0.0.1:8000/api/refresh-token/",
                    {
                        refresh: refreshToken
                    }
                );
                const newAccessToken = response.data.access;
                const newRefreshToken = response.data.refresh;
                // Store both new tokens
                localStorage.setItem("access", newAccessToken);
                localStorage.setItem("refresh", newRefreshToken);
                // Retry original request
                originalRequest.headers.Authorization =
                    `Bearer ${newAccessToken}`;
                return API(originalRequest);
            } catch (refreshError) {
                localStorage.removeItem("access");
                localStorage.removeItem("refresh");
                return Promise.reject(refreshError);
            }
        }
        return Promise.reject(error);
    }
);

export default API;
