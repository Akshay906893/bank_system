import React, { useState } from 'react';
import UserCard from './components/UserCard';
import './App.css';

const initialUsers = [
  { id: 1, name: 'Bob', designation: 'Developer', active: false },
  { id: 2, name: 'Alice', designation: 'Designer', active: true },
  { id: 3, name: 'Charlie', designation: 'Manager', active: false },
];

function App() {
  const [users, setUsers] = useState(initialUsers);
  const [markAllInactive, setMarkAllInactive] = useState(false);

  const toggleUserStatus = (id) => {
    if (markAllInactive) return;
    setUsers((prev) =>
      prev.map((user) =>
        user.id === id ? { ...user, active: !user.active } : user
      )
    );
  };

  const handleCheckboxChange = () => {
    const newState = !markAllInactive;
    setMarkAllInactive(newState);
    setUsers((prev) =>
      prev.map((user) => ({ ...user, active: newState ? false : user.active }))
    );
  };

  return (
    <main className="min-h-screen bg-gray-100 p-6 flex flex-col items-center">
      <section className="w-full max-w-3xl">
        <div className="flex items-center mb-6">
          <input
            type="checkbox"
            id="markAll"
            checked={markAllInactive}
            onChange={handleCheckboxChange}
            className="mr-2 accent-blue-500"
          />
          <label htmlFor="markAll" className="text-sm font-bold text-gray-700 uppercase">
            MARK ALL INACTIVE
          </label>
        </div>

        <div className="flex flex-col gap-6 w-full">
          {users.map((user) => (
            <UserCard
              key={user.id}
              user={user}
              onToggle={() => toggleUserStatus(user.id)}
            />
          ))}
        </div>
      </section>
    </main>
  );
}

export default App;
