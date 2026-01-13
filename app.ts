import React from 'react';

export const App: React.FC = () => {
    type PayloadType = {
        sujet: string,
        etapes: string[],
    }


    return (
        <>
        <form>
            <input type="text" placeholder="Sujet" id="sujet" />
            <textarea placeholder="Étapes une par ligne" id="etapes" />
            <button type="submit">Générer</button>
        </form>
        </>
)