import React from "react";
import { motion } from "framer-motion";
import "./Navbar.css";

const Navbar = () => {
  return (
    <motion.div
      className="navbar"
      initial={{ y: -50, opacity: 0 }}
      animate={{ y: 0, opacity: 1 }}
      transition={{ duration: 0.6, ease: "easeOut" }}
    >
      <span className="logo-text">
        <a href="https://www.perfectsolutionstr.com/tr" target="_blank" rel="noopener noreferrer">
          <img
            src="/icons/solutions.png"
            alt="logo"
            style={{ width: 64, height: 64, marginRight: 8, verticalAlign: "middle", cursor: "pointer" }}
          />
        </a>
        ᴍᴀᴘ ᴠɪᴇᴡᴇʀ
      </span>
    </motion.div>
  );
};

export default Navbar;